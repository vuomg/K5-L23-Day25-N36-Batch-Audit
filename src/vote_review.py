"""Compare each lot, before and after fixing, with the three-detector vote of cuboid-qc.

    python src/vote_detect.py            # first, inside the detector image (see its docstring)
    python src/vote_review.py <cuboid-qc> --out local/vote

The vote itself is cuboidqc.core.missing.vote. A lot box is matched to the nearest object that at least
two models see. The detectors are trained on nuScenes, so they are a second opinion, not ground truth.
"""
import argparse
import csv
import json
import math
from pathlib import Path
import statistics
import sys

SCORE = {"transfusion_l": 0.2, "voxelnext": 0.3, "centerpoint_pp": 0.3}
CLASS = {"Two_wheels": "Cyclist"}
MATCH = {"Car": 2.0, "Truck": 3.0, "Bus": 4.0, "Cyclist": 1.2, "Pedestrian": 1.0}


def load_vote(det_dir, repo):
    sys.path.insert(0, str(repo))
    from cuboidqc.core import missing

    models = {name: json.loads((det_dir / f"{name}.json").read_text(encoding="utf-8")) for name in SCORE}
    out = {}
    for key in models["voxelnext"]:
        dets = {name: {0: [missing._det(r) for r in rows[key]]} for name, rows in models.items()}
        out[key] = missing.vote(dets, 0, score_min=SCORE)
    return out


def match(box, objects, min_votes=2):
    """Nearest voted object within the class distance, or None."""
    near = [(math.hypot(o["x"] - box["x"], o["y"] - box["y"]), i, o) for i, o in enumerate(objects)
            if o["votes"] >= min_votes]
    near = [t for t in near if t[0] <= MATCH[box["label"]]]
    return min(near)[2] if near else None


def differences(box, obj):
    turn = abs((box["yaw"] - obj["yaw"] + math.pi) % math.tau - math.pi)
    return {
        "dx": box["x"] - obj["x"], "dy": box["y"] - obj["y"],
        "dist": math.hypot(box["x"] - obj["x"], box["y"] - obj["y"]),
        "dbase": (box["z"] - box["height"] / 2) - (obj["z"] - obj["h"] / 2),
        "rl": box["length"] / obj["l"], "rw": box["width"] / obj["w"], "rh": box["height"] / obj["h"],
        "turn": math.degrees(turn),
        "label": CLASS.get(obj["label"], obj["label"]),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=Path, help="thư mục repo cuboid-qc")
    ap.add_argument("--data", type=Path, default=Path("data"))
    ap.add_argument("--fixed", type=Path, default=Path("ket-qua"))
    ap.add_argument("--out", type=Path, default=Path("local/vote"))
    args = ap.parse_args()
    voted = load_vote(args.out, args.repo)

    summary, boxes_out = [], []
    for n in range(1, 7):
        lot = f"lo{n}"
        files = {"truoc": args.data / lot / "prelabel.json", "sau": args.fixed / f"{lot}_fixed.json"}
        if not files["sau"].is_file():
            files["sau"] = files["truoc"]
        for when, path in files.items():
            doc = json.loads(path.read_text(encoding="utf-8"))["frames"]
            found = {}
            total = {}
            for frame, items in doc.items():
                for i, box in enumerate(items, 1):
                    if math.hypot(box["x"], box["y"]) > 50:
                        continue
                    cls = box["label"]
                    total[cls] = total.get(cls, 0) + 1
                    obj = match(box, voted[f"{lot}/{frame}"])
                    if obj is None:
                        continue
                    d = differences(box, obj)
                    found.setdefault(cls, []).append(d)
                    if when == "sau":
                        boxes_out.append([lot, frame, f"p{i}", cls, obj["votes"], d["label"],
                                          *(round(d[k], 2) for k in ("dist", "dbase", "rl", "rw", "rh")),
                                          round(d["turn"])])
            for cls, ds in sorted(found.items()):
                med = lambda k: round(statistics.median(d[k] for d in ds), 2)
                summary.append([lot, when, cls, total[cls], len(ds), med("dx"), med("dy"), med("dbase"),
                                med("rl"), med("rw"), med("rh"),
                                round(sum(d["turn"] > 135 for d in ds) / len(ds), 2)])

    for name, header, rows in (
            ("summary.csv", "lot,when,class,n,matched,dx,dy,dbase,rl,rw,rh,share_reversed", summary),
            ("boxes.csv", "lot,frame,box_id,class,votes,vote_class,dist,dbase,rl,rw,rh,turn", boxes_out)):
        with (args.out / name).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(header.split(","))
            writer.writerows(rows)
    print((args.out / "summary.csv").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
