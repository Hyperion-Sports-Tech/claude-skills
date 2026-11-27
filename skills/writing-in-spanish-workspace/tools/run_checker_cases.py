#!/usr/bin/env python3
"""Run the checker regression cases. Usage: python3 run_checker_cases.py <check_tells.py> <cases.json>"""
import json
import re
import subprocess
import sys

checker, cases_path = sys.argv[1:3]
failures = 0
for case in json.load(open(cases_path, encoding="utf-8")):
    args = ["python3", "-I", checker, "-", "--strict"] + case.get("args", [])
    if "--variety" not in args:
        args += ["--variety", "cl"]
    run = subprocess.run(args, input=case["text"], capture_output=True, text=True)
    found = {m.group(2): m.group(1) for m in re.finditer(r"^([!-]) (.+?) \(\d+\)$", run.stdout, re.M)}
    problems = []
    for title in case.get("high", []):
        if found.get(title) != "!":
            problems.append(f"expected HIGH '{title}', got {found.get(title)}")
    for title in case.get("low", []):
        if title not in found:
            problems.append(f"expected '{title}'")
    for title in case.get("absent", []):
        if title in found:
            problems.append(f"unexpected '{title}' ({found[title]})")
    if run.returncode != case.get("strict", 0):
        problems.append(f"strict exit {run.returncode}, expected {case.get('strict', 0)}")
    status = "ok  " if not problems else "FAIL"
    failures += bool(problems)
    print(f"{status} {case['name']}" + ("" if not problems else "\n       " + "\n       ".join(problems)))
print(f"\n{failures} failing case(s)")
sys.exit(1 if failures else 0)
