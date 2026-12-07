#!/usr/bin/env python3
"""Measure N: write each leader text as the owners were given it (cut at 60 words), its note, and what the leader call was shown, from the run journals.

Usage: feedback_texts.py <out.json> <workflow id or dir> [...]
Output: {chain: {P1, N02.., NB2.., NV2..: {"text", "words", "note", "results"}}}. `results` is the RESULTS LAST PERIOD block the leader call held. The texts are synthetic.
"""
import json, re, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from transcript import load

out = {}
for wf in sys.argv[2:]:
    for label, r in load(wf).items():
        m = re.match(r"TS-C(\d+)-std-s\d+:ts_fb:(\w+):l$", label)
        if not m or not isinstance(r["answer"], dict):
            continue
        w = " ".join(str(r["answer"].get("objective") or "").split()).split(" ")
        res = re.search(r"RESULTS LAST PERIOD\n(.*?)\n\nTHE TASK EVERY OWNER", r["prompt"] or "", re.S)
        out.setdefault(m.group(1), {})[m.group(2)] = {"text": " ".join(w[:60]), "words": len([x for x in w if x]), "note": str(r["answer"].get("note") or "").strip(), "results": res.group(1) if res else None}
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
print(sys.argv[1], len(out), "chains", sum(len(v) for v in out.values()), "texts")
