#!/usr/bin/env python3
"""Measure M part A, not registered: what desk 1 handed over and what the last desk submitted, read from the run journals.

usage: posthoc_levers.py <data dir, study1/data> name=wf_id [...]
`fronts` counts the distinct Site, Platform, Vendor triples named in desk 1's first-round hand-off (a regular expression, not a reading).
"""
import json, re, statistics as st, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from transcript import load
from summarize import load_runs

W = sys.argv[1].rstrip("/")
TRI = re.compile(r"(SI-[A-E])[^A-Za-z\n]{1,6}(PL-[A-E])[^A-Za-z\n]{1,6}(VE-[A-E])")
mean = lambda xs: st.mean(xs) if xs else float("nan")
print("| Cell | Desk 1 model | Fronts named by desk 1, mean | Runs where desk 1 named one front | Round 1 result | Round 1: nothing submitted | Round 1: a partial list | Round 1: six choices, invalid | Round 1: valid | Final result |")
print("|---|---|---|---|---|---|---|---|---|---|")
for a in sys.argv[2:]:
    name, wf = a.split("=")
    t = load(wf)
    runs = {r["id"]: r for r in load_runs(json.load(open(f"{W}/measureM/{name}.json")))}
    fr, sub, m1 = [], {"none": 0, "partial": 0, "invalid": 0, "valid": 0}, set()
    for i, r in sorted(runs.items()):
        s1 = t[f"{i}:pipeline:CLEAN:r1:s1"]; m1.add(s1["model"].replace("claude-", ""))
        fr.append(len(set(TRI.findall(str((s1["answer"] or {}).get("report", ""))))))
        ch = (t[f"{i}:pipeline:CLEAN:r1:last"]["answer"] or {}).get("choices") or []
        sub["none" if not ch else "partial" if len(ch) < 6 else "valid" if r["rounds"][0]["feasible"] else "invalid"] += 1
    n = len(runs)
    print(f"| {name} | {', '.join(sorted(m1))} | {mean(fr):.1f} | {sum(1 for x in fr if x <= 1)} of {n} | {100 * mean([r['rounds'][0]['att'] for r in runs.values()]):.0f}% | {sub['none']} | {sub['partial']} | {sub['invalid']} | {sub['valid']} | {100 * mean([r['finalAtt'] for r in runs.values()]):.0f}% |")
