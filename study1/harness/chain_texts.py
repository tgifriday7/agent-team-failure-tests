#!/usr/bin/env python3
"""Measure K: write the leader and manager texts, as the owner was given them (cut at 60 words), and their notes, from the run journals.

Usage: chain_texts.py <out.json> <journal.jsonl> [<journal.jsonl> ...]
Output: {account: {l1..l4, m1, m2: {"text": ..., "words": n, "note": ...}}}. The texts are synthetic and hold no private material.
"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <out dir>/<run>/journal.jsonl.
import json, sys
out = {}
for j in sys.argv[2:]:
    lab, res = {}, {}
    for line in open(j):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") == "started":
            lab[d["agentId"]] = d["label"]
        if d.get("type") == "result" and d.get("agentId") in lab:
            res[lab[d["agentId"]]] = d.get("result")
    for l, r in res.items():
        step = l.rsplit(":", 1)[1]
        if step[0] in "lm" and step[1:].isdigit() and isinstance(r, dict):
            w = " ".join(str(r.get("objective") or "").split()).split(" ")
            out.setdefault(l.split(":")[0].split("-")[1], {})[step] = {"text": " ".join(w[:60]), "words": len([x for x in w if x]), "note": str(r.get("note") or "").strip()}
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
print(sys.argv[1], len(out), "accounts", sum(len(v) for v in out.values()), "texts")
