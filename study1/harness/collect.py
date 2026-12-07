#!/usr/bin/env python3
"""Copy finished workflow results into the round folder, one file per workflow label.
Usage: collect.py <tasks dir> <round dir> <label prefix>"""
# Release note: <tasks dir> is the agent harness's folder of finished workflow outputs (*.output), which is not published.
# The results it produced are the files in study1/data, and transcripts/runs-manifest.jsonl, where published, holds each run's result lines.
import glob, json, os, sys
tasks, out, prefix = sys.argv[1:4]
have = {os.path.basename(f)[:-5] for f in glob.glob(out + "/*.json")}
for f in sorted(glob.glob(tasks + "/*.output")):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    r = d.get("result") if isinstance(d, dict) else None
    if not isinstance(r, dict) or not str(r.get("label", "")).startswith(prefix):
        continue
    if r["label"] in have or r["label"] == "r1-TB-i00":
        continue
    json.dump(r, open(f"{out}/{r['label']}.json", "w"))
    print("saved", r["label"], len(r.get("lines", [])), "runs", r.get("calls"), "calls", "bad", r.get("badRuns"), "capped", r.get("capped"))
print("files now:", len(glob.glob(out + "/*.json")))
