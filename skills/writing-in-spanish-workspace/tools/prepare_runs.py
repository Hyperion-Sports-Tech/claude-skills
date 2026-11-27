#!/usr/bin/env python3
"""Move each configuration's outputs into run-1/ (the layout the skill-creator
aggregator expects), write timing.json from the captured task notifications,
copy eval_metadata.json next to each run, and build an anonymized folder for a
blind semantic grader.

Usage:
    python3 prepare_runs.py <iteration-dir> <agents.json> <timing.json> <blind-dir>
"""

import json
import random
import shutil
import sys
from pathlib import Path

iteration, agents_path, timing_path, blind = map(Path, sys.argv[1:5])
agents = json.loads(agents_path.read_text())
timings = json.loads(timing_path.read_text())

by_run = {v: timings.get(k) for k, v in agents.items()}

runs = []
for eval_dir in sorted(iteration.glob("eval-*")):
    for cfg in ("with_skill", "without_skill"):
        cfg_dir = eval_dir / cfg
        run_dir = cfg_dir / "run-1"
        if (cfg_dir / "outputs").is_dir() and not run_dir.exists():
            run_dir.mkdir()
            shutil.move(str(cfg_dir / "outputs"), str(run_dir / "outputs"))
        if not run_dir.exists():
            print("missing run:", run_dir)
            continue
        shutil.copy(eval_dir / "eval_metadata.json", run_dir / "eval_metadata.json")
        t = by_run.get(f"{eval_dir.name}/{cfg}")
        if t:
            (run_dir / "timing.json").write_text(json.dumps({
                "total_tokens": t["total_tokens"], "duration_ms": t["duration_ms"],
                "total_duration_seconds": round(t["duration_ms"] / 1000, 1)}, indent=2))
        else:
            print("no timing for", eval_dir.name, cfg)
        runs.append(run_dir)

# Blind copies: the grader sees r01..rNN, never the configuration name.
random.seed(20261008)
ids = [f"r{i:02d}" for i in range(1, len(runs) + 1)]
random.shuffle(ids)
blind.mkdir(parents=True, exist_ok=True)
mapping = {}
for rid, run_dir in zip(ids, runs):
    dst = blind / rid
    dst.mkdir(exist_ok=True)
    for name in ("deliverable.md", "response.md"):
        src = run_dir / "outputs" / name
        if src.exists():
            shutil.copy(src, dst / name)
    meta = json.loads((run_dir / "eval_metadata.json").read_text())
    (dst / "task.json").write_text(json.dumps({"eval_name": meta["eval_name"], "prompt": meta["prompt"]},
                                              ensure_ascii=False, indent=2))
    mapping[rid] = str(run_dir)
(blind / "mapping.json").write_text(json.dumps(mapping, indent=2))
print(f"{len(runs)} runs prepared, blind copies in {blind}")
