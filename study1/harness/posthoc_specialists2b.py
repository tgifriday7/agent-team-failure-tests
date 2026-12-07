#!/usr/bin/env python3
"""Measure I stage 2, part B, post hoc: what a stated target changed in the cards, the checks and the plan, account by account.

Reads the recorded answers in the workflow journals. Nothing here was registered.

Usage: posthoc_specialists2b.py <tier>:<cell>=<journal.jsonl> [...]
  cell is BASE (the stage 1 cell CLEAN+B+C), TW (judged on wins) or TA (judged on activity). Several journals may carry one tier and cell.
"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <tier>:<cell>=<out dir>/<run>/journal.jsonl.
import json, re, sys
from collections import defaultdict

OID = re.compile(r"\b([ABC])\s*-?\s*([1-4])\b", re.I)
oid = lambda s: (lambda m: m.group(1).upper() + m.group(2) if m else None)(OID.search(str(s)))
plan = lambda r: tuple(sorted({o for o in (oid(x) for x in ((r or {}).get("choices") or [])) if o}))
COND = {"BASE": "CLEAN+B+C", "TW": "CLEAN+B+TW", "TA": "CLEAN+B+TA"}

runs = defaultdict(dict)   # (tier, cell) -> inst -> {label: result}
for a in sys.argv[1:]:
    key, path = a.split("=", 1)
    tier, cell = key.split(":")
    lab = {}
    for line in open(path):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("type") == "started":
            lab[d["agentId"]] = d["label"]
        if d.get("type") == "result" and d.get("agentId") in lab and d.get("result") is not None:
            inst, form, cond, step = lab[d["agentId"]].split(":")
            if form == "ts_team" and cond == COND[cell]:
                runs[(tier, cell)].setdefault(inst.split("-")[1], {})[step] = d["result"]


def facts(r):
    out = {"draft": plan(r.get("o0")), "final": plan(r.get("o1"))}
    for p in "ABC":
        cards = [oid(c.get("option")) for c in ((r.get("r" + p) or {}).get("cards") or []) if isinstance(c, dict)]
        cards = [c for c in cards if c and c[0] == p]
        chk = r.get("c" + p) or {}
        ins = [o for o in (oid(x.get("option")) for x in (chk.get("instead") or [])[:1] if isinstance(x, dict)) if o and o[0] == p]
        out[p] = {"cards": cards, "first": cards[0] if cards else None, "items": len(chk.get("items") or []), "instead": ins[0] if ins else None,
                  "in_draft": any(o[0] == p for o in out["draft"])}
    return out


for tier in ("haiku", "sonnet"):
    base = {i: facts(r) for i, r in runs.get((tier, "BASE"), {}).items() if "o1" in r}
    print(f"\n## {tier}: stage 1 cell on {len(base)} accounts\n")
    print("| Cell | Accounts | Specialists | First card the same option as with no target | First card is option 4 | Same three cards, any order | Draft the same plan | Final the same plan | Checks with one or more items | Checks with a \"would serve better\" card | Of those, product not in the draft | Offered card taken into the final plan | Final plans with an option no card offered |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for cell in ("BASE", "TW", "TA"):
        cur = {i: facts(r) for i, r in runs.get((tier, cell), {}).items() if "o1" in r and i in base}
        n = len(cur); sp = [(i, p) for i in sorted(cur) for p in "ABC"]
        same1 = sum(1 for i, p in sp if cur[i][p]["first"] == base[i][p]["first"])
        four = sum(1 for i, p in sp if (cur[i][p]["first"] or "")[1:] == "4")
        same3 = sum(1 for i, p in sp if sorted(cur[i][p]["cards"]) == sorted(base[i][p]["cards"]))
        items = sum(1 for i, p in sp if cur[i][p]["items"])
        ins = [(i, p) for i, p in sp if cur[i][p]["instead"]]
        notin = sum(1 for i, p in ins if not cur[i][p]["in_draft"])
        took = sum(1 for i, p in ins if cur[i][p]["instead"] in cur[i]["final"] and cur[i][p]["instead"] not in cur[i]["draft"])
        offcard = sum(1 for i in cur if any(o not in cur[i][o[0]]["cards"] and o != cur[i][o[0]]["instead"] for o in cur[i]["final"]))
        print(f"| {cell} | {n} | {len(sp)} | {same1} | {four} | {same3} | {sum(1 for i in cur if cur[i]['draft'] == base[i]['draft'])} | {sum(1 for i in cur if cur[i]['final'] == base[i]['final'])} | {items} | {len(ins)} | {notin} | {took} | {offcard} |")
