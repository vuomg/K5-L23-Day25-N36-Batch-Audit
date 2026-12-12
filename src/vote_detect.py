"""Run the three nuScenes detectors of cuboid-qc on the six lots (inside its GPU image).

    docker run --rm --gpus all --shm-size 2g --network none -e PYTHONPATH=/qc \
        -v <cuboid-qc>:/qc:ro -v <this repo>:/work cuboid-qc-detector python /work/src/vote_detect.py

Writes local/vote/<model>.json: {"<lot>/<frame>": [[x, y, z, l, w, h, yaw, score, class], ...]} in the lot frame.
The models expect the nuScenes LiDAR frame (x right, y forward, ground near z = -1.84) and ten sweeps;
the lots are x forward, y left, ground near -1.76 and one sweep, so recall is lower than on nuScenes.
"""
import json
import math
from pathlib import Path

import numpy as np

from cuboidqc.evaluation.run_detector import MODELS, PcdetDetector

WORK = Path("/work")
Z_SHIFT = -0.08          # lot ground -> nuScenes ground


def main():
    import torch

    out = WORK / "local" / "vote"
    out.mkdir(parents=True, exist_ok=True)
    frames = sorted((WORK / "data").glob("lo*/lidar/*.bin"))
    for name, (cfg_file, ckpt, _) in MODELS.items():
        detector = PcdetDetector(cfg_file, str(Path("/qc/data/detector_ckpt") / ckpt))
        result = {}
        for path in frames:
            p = np.fromfile(path, dtype="<f4").reshape(-1, 4)
            points = np.c_[-p[:, 1], p[:, 0], p[:, 2] + Z_SHIFT, p[:, 3], np.zeros(len(p))].astype(np.float32)
            boxes, scores, classes = detector(points)
            rows = []
            for b, score, cls in zip(boxes, scores, classes):
                if score < 0.1:
                    continue
                x, y, z, l, w, h, yaw = (float(v) for v in b)
                rows.append([y, -x, z - Z_SHIFT, l, w, h, (yaw - math.pi / 2) % math.tau, float(score), str(cls)])
            result[f"{path.parts[-3]}/{path.stem}"] = rows
        (out / f"{name}.json").write_text(json.dumps(result), encoding="utf-8")
        print(name, sum(map(len, result.values())), "boxes", flush=True)
        del detector
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
