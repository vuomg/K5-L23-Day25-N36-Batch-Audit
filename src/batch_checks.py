"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Box rules come from Day 24. Lot rules cover height (L-Z), size (L-SIZE), position (L-XY)
and heading (L-YAW); thresholds follow ket-qua/audit_plan.md and its change log.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

# Lot rules only judge classes with enough boxes in the lot.
MIN_N = 10
# Median (length, width, height) the model usually produces, taken across the six lots.
# The model draws cars shorter than the VF reference, so Table 4.3 alone is too blunt here.
TYPICAL_SIZE = {"Car": (4.04, 1.73, 1.50), "Cyclist": (1.89, 0.70, 1.75)}
# Typical (box base - local ground) on lots without a height problem.
TYPICAL_GAP = 0.08
SHIFTS = np.round(np.arange(-1.5, 1.51, 0.05), 2)


def of_class(lot, cls):
    return [b for b in lot if b["label"] == cls]


def result(flag, kind, evidence):
    return {"flag": flag, "type": kind if flag else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    """L-Z: median gap between box base and the ground around it above 0.3 m in every measured class.

    A lot-wide height error lifts all classes together; one class alone just over the line is
    usually terrain (seen on lo1 cyclists, 0.31 m, while its 142 cars sit at 0.08 m).
    The price: a height error confined to one class is missed.

    Measured against local ground, not REF_BASE, so a sloped road does not raise a false alarm.
    Pedestrians are left out: they often stand on kerbs and there are few of them.
    """
    evidence, gaps = {}, []
    for cls in TYPICAL_SIZE:
        group = of_class(lot, cls)
        found = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
        if len(found) < MIN_N:
            continue
        gap = statistics.median(found)
        key = cls.lower()
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_base_{key}"] = round(statistics.median(base(b) for b in group), 3)
        evidence[f"median_gap_ground_{key}"] = round(gap, 3)
        gaps.append(gap)
    flag = bool(gaps) and all(abs(g) > 0.3 for g in gaps)
    if flag:
        evidence["suggest_dz"] = round(TYPICAL_GAP - statistics.mean(gaps), 2)
    return result(flag, "L-Z", evidence)


def batch_rule_size(lot, ctx):
    """L-SIZE: overall scale (geometric mean of the l, w, h ratios) more than 8% from typical."""
    evidence, flag = {}, False
    for cls, typical in TYPICAL_SIZE.items():
        group = of_class(lot, cls)
        if len(group) < MIN_N:
            continue
        medians = [statistics.median(b[k] for b in group) for k in "lwh"]
        scale = math.prod(m / t for m, t in zip(medians, typical)) ** (1 / 3)
        if abs(scale - 1) > 0.08:
            flag = True
            key = cls.lower()
            low_high = SIZES[cls]
            inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", low_high)) for b in group)
            evidence.update({
                f"n_{key}": len(group),
                f"median_lwh_{key}": [round(m, 2) for m in medians],
                f"typical_lwh_{key}": list(typical),
                f"scale_{key}": round(scale, 3),
                f"share_in_table_4_3_{key}": round(inside / len(group), 2),
                f"suggest_scale_{key}": round(1 / scale, 2),
            })
    return result(flag, "L-SIZE", evidence)


def best_shift(boxes, ctx):
    """The single (dx, dy) that puts the most above-ground LiDAR points inside all these boxes."""
    sx, sy = (a.ravel() for a in np.meshgrid(SHIFTS, SHIFTS, indexing="ij"))
    total, used = np.zeros(len(sx)), 0
    for box in boxes:
        ground = ctx.ground_z(box)
        if ground is None:
            continue
        pts = ctx.points(box["frame"])
        dx, dy, z = pts[:, 0] - box["x"], pts[:, 1] - box["y"], pts[:, 2]
        near = ((np.abs(dx) < 5) & (np.abs(dy) < 5) & (z > ground + 0.3)
                & (z < ground + max(box["h"], 1.5) + 0.3))
        dx, dy = dx[near], dy[near]
        if len(dx) < 10:
            continue
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        u, v = c * dx + s * dy, -s * dx + c * dy
        du, dv = c * sx + s * sy, -s * sx + c * sy
        counts = ((np.abs(u[None, :] - du[:, None]) <= box["l"] / 2)
                  & (np.abs(v[None, :] - dv[:, None]) <= box["w"] / 2)).sum(axis=1)
        if counts.max() >= 10:
            total += counts / counts.max()
            used += 1
    if used < MIN_N:
        return None
    top = total >= total.max() * 0.99
    zero = int(np.argmin(np.hypot(sx, sy)))
    return float(sx[top].mean()), float(sy[top].mean()), used, total.max() / used, total[zero] / used


def batch_rule_xy(lot, ctx):
    """L-XY: every measured class wants the same kind of move, more than 0.25 m.

    Requiring all classes keeps a size error on one class (which also moves the best fit) out.
    """
    evidence, found = {}, []
    for cls in TYPICAL_SIZE:
        fit = best_shift(of_class(lot, cls), ctx)
        if fit is None:
            continue
        x, y, used, at_best, at_zero = fit
        key = cls.lower()
        evidence.update({
            f"n_{key}": used,
            f"best_shift_{key}": [round(x, 2), round(y, 2)],
            f"fit_at_best_{key}": round(at_best, 3),
            f"fit_now_{key}": round(at_zero, 3),
        })
        found.append((x, y))
    flag = bool(found) and all(math.hypot(x, y) > 0.25 for x, y in found)
    if flag:
        evidence["suggest_dx_dy"] = [round(statistics.mean(v), 2) for v in zip(*found)]
    return result(flag, "L-XY", evidence)


def batch_rule_yaw(lot, ctx):
    """L-YAW: among Cyclist-Car pairs within 8 m that share a road axis, over 60% point opposite ways.

    A hint only (two-way traffic produces opposite pairs too): confirm on the camera images.
    """
    cyclists = of_class(lot, "Cyclist")
    same = opposite = 0
    for box in cyclists:
        for other in ctx.neighbors(box, 8):
            if other["label"] != "Car":
                continue
            diff = abs((box["yaw"] - other["yaw"] + math.pi) % math.tau - math.pi)
            same += diff < math.pi / 4
            opposite += diff > 3 * math.pi / 4
    pairs = same + opposite
    share = opposite / pairs if pairs else 0.0
    flag = len(cyclists) >= MIN_N and pairs >= MIN_N and share > 0.6
    return result(flag, "L-YAW", {"n_cyclist": len(cyclists), "parallel_pairs": pairs,
                                  "share_opposite": round(share, 2)})


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
