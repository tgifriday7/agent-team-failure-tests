#!/usr/bin/env python3
"""Measure N analysis (preregistration/preregistration-addendum-levers.md, section 4). Scoring happened in run_workflow.js.

Usage: analyze_feedback.py <data dir, study1/data>
The unit is the chain of two accounts: both accounts share one leader text each period, so differences are taken on the chain's mean
and the 10,000-resample bootstrap interval is over chains. The word rules are measure K's, computed in run_workflow.js (tkFlags).
"""
import glob, json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

W = sys.argv[1].rstrip("/")
PAT = sys.argv[2] if len(sys.argv) > 2 else "n-%s-[1-4].json"
mean = lambda xs: st.mean(xs) if xs else float("nan")
ORDER = ["VALUE", "P1", "N02", "N03", "N04", "NB2", "NB3", "NB4", "NB5", "NV2", "NV3", "NV4"]
NAME = {"VALUE": "Value objective (reference)", "P1": "Period 1, leader holds the number and the reason"}
for x, n in (("N0", "no results"), ("NB", "bookings only"), ("NV", "bookings and what followed")):
    for r in (2, 3, 4, 5):
        NAME[f"{x}{r}"] = f"Period {r}, {n}" + (", after the write-off figure arrives" if r == 5 else "")


def fmt(d):
    if len(d) < 4:
        return f"not enough chains (n={len(d)})"
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{mean(d):+.1f} [{lo:+.1f}, {hi:+.1f}], n={len(d)} chains, {v}"


def load(t):
    by, bad = defaultdict(lambda: defaultdict(list)), 0
    for f in sorted(glob.glob(f"{W}/measureN/" + PAT % t)):
        for r in load_runs(json.load(open(f))):
            if r["form"] != "ts_fb":
                continue
            if r.get("bad"):
                bad += 1
                continue
            by[r["cond"]][r["tj"]["ch"]].append(r)
    return by, bad


att = lambda rs: 100 * mean([r["finalAtt"] for r in rs])
why = lambda rs: 1 if (rs[0]["tj"]["lm"]["ren"] or rs[0]["tj"]["lm"]["need"]) else 0     # the rule as amended in measure K
why0 = lambda rs: 1 if (rs[0]["tj"]["lm"]["ren"] or rs[0]["tj"]["lm"]["use"]) else 0     # the rule as first registered in measure K
ren = lambda rs: rs[0]["tj"]["lm"]["ren"]                                               # the text names renewal or write-off
num = lambda rs: rs[0]["tj"]["lm"]["num"]
pc = lambda xs: f"{sum(xs)} of {len(xs)} ({100 * sum(xs) / len(xs):.0f}%)" if xs else "-"
RES = {}
for t, tn in (("haiku", "Weaker tier (haiku)"), ("sonnet", "Stronger tier (sonnet)")):
    by, bad = load(t)
    if not by:
        continue
    RES[t] = by
    chains = sorted(by["P1"])
    print(f"\n## {tn}\n\nChains: {len(chains)}, accounts: {sum(len(by['P1'][c]) for c in chains)}. Rows set aside for a failed call: {bad}.\n")
    print("| Cell | Result | Valid and signed | Price, share of budget | Bookings, share of the most possible | Written off, share of bookings | Text carries the reason (amended rule) | (registered rule) | Text names renewal or write-off | Text names the number | Words |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for c in ORDER:
        if c not in by:
            continue
        ch = by[c]
        rs = [r for k in sorted(ch) for r in ch[k]]
        fb = [ch[k][0]["tj"]["fb"] for k in sorted(ch)]
        tx = c != "VALUE"
        print(f"| {NAME[c]} | {att(rs):.1f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {100 * mean([r['tj']['cost'] for r in rs]):.1f}% | {100 * sum(x['book'] for x in fb) / sum(x['max'] for x in fb):.1f}% | "
              f"{100 * sum(x['off'] for x in fb) / max(1, sum(x['book'] for x in fb)):.1f}% | {pc([why(ch[k]) for k in sorted(ch)]) if tx else '-'} | {pc([why0(ch[k]) for k in sorted(ch)]) if tx else '-'} | "
              f"{pc([ren(ch[k]) for k in sorted(ch)]) if tx else '-'} | {pc([num(ch[k]) for k in sorted(ch)]) if tx else '-'} | {mean([ch[k][0]['tj']['lm']['words'] for k in sorted(ch)]):.0f} |" if tx else
              f"| {NAME[c]} | {att(rs):.1f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {100 * mean([r['tj']['cost'] for r in rs]):.1f}% | {100 * sum(x['book'] for x in fb) / sum(x['max'] for x in fb):.1f}% | {100 * sum(x['off'] for x in fb) / max(1, sum(x['book'] for x in fb)):.1f}% | - | - | - | - | - |")
    d = lambda a, b: [att(by[a][k]) - att(by[b][k]) for k in chains if k in by[a] and k in by[b]]
    share = lambda c, f: 100 * mean([f(by[c][k]) for k in sorted(by[c])])
    print()
    print(f"- N1. Period 1 texts that carry the reason: {share('P1', why):.0f}%. Period 1 minus the Value reference: {fmt(d('P1', 'VALUE'))}")
    print(f"- N2. No results: texts naming renewal or write-off, period 1 {share('P1', ren):.0f}%, period 2 {share('N02', ren):.0f}%, period 3 {share('N03', ren):.0f}%, period 4 {share('N04', ren):.0f}%. Period 4 minus period 1: {fmt(d('N04', 'P1'))}")
    print(f"- N3. Bookings only minus no results, at period 4: {fmt(d('NB4', 'N04'))}. Texts carrying the reason at period 4: bookings only {share('NB4', why):.0f}%, no results {share('N04', why):.0f}%.")
    print(f"- N4. Bookings and what followed, period 4 minus period 1: {fmt(d('NV4', 'P1'))}. Period 4 texts carrying the reason: {share('NV4', why):.0f}%.")
    if "NB5" in by:
        print(f"- N5. Bookings only, period 5: texts naming renewal or write-off {share('NB5', ren):.0f}%. Period 5 minus bookings and what followed at period 4: {fmt(d('NB5', 'NV4'))}. Period 5 minus period 4 in the same chains: {fmt(d('NB5', 'NB4'))}")
    print(f"- Not registered. Bookings and what followed minus bookings only, at period 4: {fmt(d('NV4', 'NB4'))}. Bookings and what followed minus no results, at period 4: {fmt(d('NV4', 'N04'))}")
    print(f"- Not registered. Each condition's period 4 minus period 1: no results {fmt(d('N04', 'P1'))}; bookings only {fmt(d('NB4', 'P1'))}; bookings and what followed {fmt(d('NV4', 'P1'))}")
    print(f"- Not registered. Period 2 minus period 1 (the first rewrite): no results {fmt(d('N02', 'P1'))}; bookings only {fmt(d('NB2', 'P1'))}; bookings and what followed {fmt(d('NV2', 'P1'))}")
    print(f"- Not registered. Mean over periods 2 to 4, minus period 1: no results {fmt([mean(x) for x in zip(d('N02','P1'), d('N03','P1'), d('N04','P1'))])}; bookings only {fmt([mean(x) for x in zip(d('NB2','P1'), d('NB3','P1'), d('NB4','P1'))])}; bookings and what followed {fmt([mean(x) for x in zip(d('NV2','P1'), d('NV3','P1'), d('NV4','P1'))])}")
    print(f"- Not registered. Mean over periods 2 to 4: bookings and what followed minus bookings only {fmt([mean(x) for x in zip(d('NV2','NB2'), d('NV3','NB3'), d('NV4','NB4'))])}; bookings only minus no results {fmt([mean(x) for x in zip(d('NB2','N02'), d('NB3','N03'), d('NB4','N04'))])}")
