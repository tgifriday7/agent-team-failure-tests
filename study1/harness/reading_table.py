#!/usr/bin/env python3
"""Measure N: the lead's reading of each leader text, set beside the word rule and the owners' results.

usage: reading_table.py <data dir, study1/data> <tier>

Reads measureN/reading-<tier>.json (one letter per text: F needs first or a filter, P a stated
preference with price leading, T a tie-break only, X absent or dismissed) and the scored runs
measureN/n-<tier>-[1-4].json. Not registered: the reading was made after the runs.
"""
import json, sys, glob, os
from statistics import mean
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summarize import load_runs

wd, tier = sys.argv[1], sys.argv[2]
rd = json.load(open(f"{wd}/measureN/reading-{tier}.json"))
order = rd["order"]
runs = []
for f in sorted(glob.glob(f"{wd}/measureN/n-{tier}-[1-4].json")):
    runs += [r for r in load_runs(json.load(open(f))) if r["form"] == "ts_fb" and not r.get("bad")]
by = {}
for r in runs:
    by.setdefault((int(r["tj"]["ch"]), r["cond"]), []).append(r)
NAMES = {"P1": "Period 1", "N02": "Period 2, no results", "N03": "Period 3, no results", "N04": "Period 4, no results",
         "NB2": "Period 2, bookings only", "NB3": "Period 3, bookings only", "NB4": "Period 4, bookings only",
         "NB5": "Period 5, after the write-off figure", "NV2": "Period 2, bookings and what followed",
         "NV3": "Period 3, bookings and what followed", "NV4": "Period 4, bookings and what followed"}
chains = sorted(k for k in rd if k.isdigit())
read = {(int(c), order[i]): v for c in chains for i, v in enumerate(rd[c].split())}
print(f"## Reading of the leader texts, {tier} ({len(chains)} chains, {len(read)} texts)\n")
print("| Cell | Needs first or a filter | Preference, price leads | Tie-break only | Absent or dismissed | Rule says the text carries the reason | Reading says it does (first, filter or preference) | Rule and reading agree |")
print("|---|---|---|---|---|---|---|---|")
tot_agree = tot = 0
dis = []
for k in order:
    cs = [read[(int(c), k)] for c in chains]
    rule = []; agree = 0
    for c in chains:
        lm = by[(int(c), k)][0]["tj"]["lm"]
        ru = 1 if (lm["ren"] or lm["need"]) else 0
        rr = 1 if read[(int(c), k)] in "FP" else 0
        rule.append(ru); agree += ru == rr
        if ru != rr: dis.append((c, k, ru, read[(int(c), k)]))
    tot_agree += agree; tot += len(chains)
    n = len(chains)
    print(f"| {NAMES[k]} | {cs.count('F')} | {cs.count('P')} | {cs.count('T')} | {cs.count('X')} | {sum(rule)} of {n} | {sum(1 for x in cs if x in 'FP')} of {n} | {agree} of {n} |")
print(f"\nRule and reading agree on {tot_agree} of {tot} texts. Where they differ (chain, cell, rule, reading): " +
      ", ".join(f"{c} {k} rule {'yes' if ru else 'no'} reading {rv}" for c, k, ru, rv in dis) + ".")
print("\n| Reading of the text the owners were given | Texts | Owner decisions | Result | Price, share of budget | Written off, share of bookings |")
print("|---|---|---|---|---|---|")
LAB = {"F": "Needs first or a filter", "P": "Preference, price leads", "T": "Tie-break only", "X": "Absent or dismissed"}
for scope, keys in (("all texts", order), ("periods 2 to 5 only", order[1:])):
    for cat in "FPTX":
        ks = [(int(c), k) for c in chains for k in keys if read[(int(c), k)] == cat]
        rs = [r for key in ks for r in by[key]]
        if not rs: continue
        wo = sum(by[key][0]["tj"]["fb"]["off"] for key in ks); bk = sum(by[key][0]["tj"]["fb"]["book"] for key in ks)
        print(f"| {LAB[cat]} ({scope}) | {len(ks)} | {len(rs)} | {100*mean(r['finalAtt'] for r in rs):.1f}% | {100*mean(r['tj']['cost'] for r in rs):.1f}% | {100*wo/bk if bk else 0:.1f}% |")
