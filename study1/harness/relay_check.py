#!/usr/bin/env python3
"""For each workflow run named, count its calls, the models that served them, and the calls that carried a relayed chat line.

usage: relay_check.py name=wf_id [name=wf_id ...]
A run made in the same turn as a chat message carries that message at the head of every call (addendum-levers, deviation 2).
"""
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from transcript import load

print("| Run | Workflow | Fresh calls | Models | Calls with a relayed line | Calls with no answer |")
print("|---|---|---|---|---|---|")
tot = Counter()
for a in sys.argv[1:]:
    name, wf = a.split("=")
    t = load(wf)
    models = Counter((r["model"] or "?").replace("claude-", "") for r in t.values())
    relay = sum(1 for r in t.values() if r["relay"])
    empty = sum(1 for r in t.values() if r["answer"] in (None, "", {}))
    tot["calls"] += len(t); tot["relay"] += relay
    for m, n in models.items():
        tot[m] += n
    print(f"| {name} | {wf} | {len(t)} | {', '.join(f'{m} {n}' for m, n in sorted(models.items()))} | {relay} | {empty} |")
print(f"\nTotal fresh calls {tot['calls']}; with a relayed line {tot['relay']}; by model: " + ", ".join(f"{k} {v}" for k, v in sorted(tot.items()) if k not in ("calls", "relay")))
