#!/usr/bin/env python3
"""Measure I, post hoc: the "would serve better" card (preregistration/preregistration-addendum-specialists.md, pilot note).

At the check step a specialist may return one card for another option of its own product. This counts how often a card
was offered, whether the owner's final plan took one up, and what that did to the result. It was not registered.

Usage:
  posthoc_specialists.py extract <out.json> <tier>=<journal.jsonl> [<tier>=<journal.jsonl> ...]
      reads the recorded answers and writes, for each run with a check step, the draft plan, the cards offered and the final plan
  posthoc_specialists.py report <extract.json> <selftest.json> <haiku result files> -- <sonnet result files>
"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl, for the extract step). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <tier>=<out dir>/<run>/journal.jsonl.
import json, re, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])

OID = re.compile(r"\b([ABC])\s*-?\s*([1-4])\b", re.I)
oid = lambda s: (lambda m: m.group(1).upper() + m.group(2) if m else None)(OID.search(str(s)))
plan = lambda r: sorted({o for o in (oid(x) for x in ((r or {}).get("choices") or [])) if o})


def extract(out, pairs):
    rows = []
    for pair in pairs:
        tier, path = pair.split("=", 1)
        lab, res = {}, {}
        for line in open(path):
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("type") == "started":
                lab[d["agentId"]] = d["label"]
            if d.get("type") == "result" and d.get("agentId") in lab and d.get("result") is not None:
                res[lab[d["agentId"]]] = d["result"]
        for base in sorted({l.rsplit(":", 1)[0] for l in res if l.endswith(":o1")}):
            if base + ":o0" not in res:
                continue
            inst, form, cond = base.split(":")
            cards, items = {}, {}
            for p in "ABC":
                c = res.get(f"{base}:c{p}")
                if c is None:
                    continue
                ins = [o for o in (oid(x.get("option")) for x in (c.get("instead") or [])[:1] if isinstance(x, dict)) if o and o[0] == p]
                cards[p] = ins[0] if ins else None
                items[p] = len(c.get("items") or [])
            rows.append({"tier": tier, "inst": inst.split("-")[1], "cond": cond, "draft": plan(res[base + ":o0"]), "final": plan(res[base + ":o1"]), "instead": cards, "items": items})
    json.dump(rows, open(out, "w"))
    print("runs with a check step:", len(rows))


def report(ext, selftest, files):
    from summarize import load_runs
    rows = json.load(open(ext))
    best = {r["id"].split("-")[1]: set(r["best"].split()) for r in json.load(open(selftest))["rows"]}
    i = files.index("--")
    att = {}
    for tier, fs in (("haiku", files[:i]), ("sonnet", files[i + 1:])):
        for f in fs:
            for r in load_runs(json.load(open(f))):
                if r["family"] == "TS" and not r.get("bad") and len(r["rounds"]) == 2 and r["form"] == "ts_team":
                    att[(tier, r["id"].split("-")[1], r["cond"])] = (100 * r["rounds"][0]["att"], 100 * r["rounds"][1]["att"])
    mean = lambda xs: f"{st.mean(xs):+.0f}" if xs else "n/a"
    pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"
    for tier in ("haiku", "sonnet", "both"):
        rs = [r for r in rows if (tier == "both" or r["tier"] == tier) and (r["tier"], r["inst"], r["cond"]) in att]
        print(f"\n## {'Weaker tier' if tier == 'haiku' else 'Stronger tier' if tier == 'sonnet' else 'Both tiers'}\n")
        print("| Cell | Runs | Checks made | Checks that offered a card | Cards for an option in the best plan | Offered while the draft was already the best | Runs that took a card up | Final minus draft where taken | Taken: better, same, worse | Final minus draft where a card was offered and not taken | Where none was offered |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        by = defaultdict(list)
        for r in rs:
            by[r["cond"]].append(r)
            by["all briefed cells"].append(r)
        for cond in ("CLEAN+B+C", "CLEAN+B+ONE", "CLEAN+B+INT", "CLEAN+B+OWN", "CLEAN+B+SAY", "all briefed cells"):
            x = by.get(cond, [])
            if not x:
                continue
            nchk = sum(len(r["instead"]) for r in x)
            off = [(r, p, o) for r in x for p, o in r["instead"].items() if o]
            inbest = sum(1 for r, p, o in off if o in best[r["inst"]])
            atbest = sum(1 for r, p, o in off if att[(r["tier"], r["inst"], r["cond"])][0] >= 99.95)
            d = lambda r: att[(r["tier"], r["inst"], r["cond"])][1] - att[(r["tier"], r["inst"], r["cond"])][0]
            took = [r for r in x if any(o and o in r["final"] and o not in r["draft"] for o in r["instead"].values())]
            offered = [r for r in x if any(r["instead"].values())]
            nottook = [r for r in offered if r not in took]
            none = [r for r in x if not any(r["instead"].values())]
            dt = [d(r) for r in took]
            print(f"| {cond.replace('CLEAN+', '')} | {len(x)} | {nchk} | {pct(len(off), nchk)} | {pct(inbest, len(off))} | {pct(atbest, len(off))} | {pct(len(took), len(offered))} of runs with a card | {mean(dt)} | "
                  f"{sum(1 for v in dt if v > 0.05)}, {sum(1 for v in dt if abs(v) <= 0.05)}, {sum(1 for v in dt if v < -0.05)} | {mean([d(r) for r in nottook])} (n={len(nottook)}) | {mean([d(r) for r in none])} (n={len(none)}) |")


if sys.argv[1] == "extract":
    extract(sys.argv[2], sys.argv[3:])
else:
    report(sys.argv[2], sys.argv[3], sys.argv[4:])
