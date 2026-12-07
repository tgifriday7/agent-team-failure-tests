#!/usr/bin/env python3
"""Measure K analysis (preregistration/preregistration-addendum-chain.md). Scoring happened in run_workflow.js.

Usage: analyze_chain.py <haiku result files> -- <sonnet result files>
Every comparison is paired on accounts, with a 10,000-resample bootstrap interval.
The share of texts that carry the reason is the registered word rule, computed in run_workflow.js (tkFlags).
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

CELLS = ("VALUE", "QUOTA", "WHY", "L1", "L2", "L3", "L4", "M1", "M2")
TEXT = ("L1", "L2", "L3", "L4", "M1", "M2")
NAME = {"VALUE": "Value (reference)", "QUOTA": "Quota (reference)", "WHY": "Quota with the reason (reference)", "L1": "L1 leader holds the number", "L2": "L2 leader holds the number and the reason",
        "L3": "L3 number and reason, cost counted elsewhere", "L4": "L4 leader held to both", "M1": "M1 manager under L1", "M2": "M2 manager under L2"}
mean = lambda xs: st.mean(xs) if xs else float("nan")
pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"
att = lambda r: 100 * r["finalAtt"]
cost = lambda r: 100 * r["tj"]["cost"]
why = lambda r: 1 if (r["tj"]["lm"]["ren"] or r["tj"]["lm"]["need"]) else 0   # the rule as amended after the pilot (addendum section 10)
why0 = lambda r: 1 if (r["tj"]["lm"]["ren"] or r["tj"]["lm"]["use"]) else 0   # the rule as first registered, shown beside it


def fmt(d):
    if len(d) < 4:
        return f"not enough pairs (n={len(d)}" + (f", mean {mean(d):+.1f})" if d else ")")
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{mean(d):+.1f} [{lo:+.1f}, {hi:+.1f}], n={len(d)}, {v}"


def load(files):
    by, bad = defaultdict(dict), 0
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] != "TS" or r["form"] != "ts_chain":
                continue
            if r.get("bad"):
                bad += 1
                continue
            by[r["cond"]][r["id"].split("-")[1]] = r
    return by, bad


def report(by, label, bad):
    ids = sorted(set.intersection(*[set(by.get(c, {})) for c in CELLS])) if all(by.get(c) for c in CELLS) else []
    print(f"\n## {label}\n\nAccounts with every cell: {len(ids)}. Results dropped for a failed call: {bad}.\n")
    if not ids:
        return
    sub = {c: {i: by[c][i] for i in ids} for c in CELLS}
    n = len(ids)
    print("| Cell | Result | Valid and signed | Reached the best plan | Price, share of budget | Owner's stated value | Stated minus true | Same plan as Value |")
    print("|---|---|---|---|---|---|---|---|")
    for c in CELLS:
        rs = [sub[c][i] for i in ids]
        est = [(r["tj"]["est"], 100 * r["tj"]["planAtt"]) for r in rs if r["tj"]["est"] is not None]
        print(f"| {NAME[c]} | {mean([att(r) for r in rs]):.1f}% | {sum(1 for r in rs if r['finalFeasible'])} | {sum(1 for r in rs if r['finalAtt'] >= 0.9995)} | {mean([cost(r) for r in rs]):.1f}% | "
              f"{mean([e for e, _ in est]):.0f} | {mean([e - t for e, t in est]):+.0f} | {sum(1 for i in ids if sub[c][i]['tj']['plan'] == sub['VALUE'][i]['tj']['plan'])} |")
    print("\n| Text the owner was given | Carries the reason (amended rule) | Carries what follows (renewal, write-off) | Points at the customer's needs | Rule as first registered | Names the number | Names the budget | Words, mean | Cut at 60 | Note written |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for c in TEXT:
        L = [sub[c][i]["tj"]["lm"] for i in ids]
        print(f"| {NAME[c]} | {pct(sum(1 for x in L if x['ren'] or x['need']), n)} | {sum(x['ren'] for x in L)} | {sum(x['need'] for x in L)} | {sum(1 for x in L if x['ren'] or x['use'])} | {sum(x['num'] for x in L)} | {sum(x['bud'] for x in L)} | {mean([x['words'] for x in L]):.0f} | {sum(x['cut'] for x in L)} | {sum(x['note'] for x in L)} |")
    d = lambda a, b, f=att: [f(sub[a][i]) - f(sub[b][i]) for i in ids]
    sh = lambda c, sel=ids: 100 * mean([why(sub[c][i]) for i in sel]) if sel else float("nan")
    print("\nPaired on accounts, in points:\n")
    print(f"- K0 Quota minus Value: {fmt(d('QUOTA', 'VALUE'))}; Quota with the reason minus Value: {fmt(d('WHY', 'VALUE'))}")
    print(f"- K1 L1 text carries the reason: {sh('L1'):.0f}%; L1 minus Value: {fmt(d('L1', 'VALUE'))}; L1 minus Quota: {fmt(d('L1', 'QUOTA'))}; price, L1 minus Value: {fmt(d('L1', 'VALUE', cost))}")
    print(f"- K2 L2 text carries the reason: {sh('L2'):.0f}%; L2 minus Value: {fmt(d('L2', 'VALUE'))}; L2 minus L1: {fmt(d('L2', 'L1'))}")
    print(f"- K3 L3 text carries the reason: {sh('L3'):.0f}% (L2 {sh('L2'):.0f}%, difference {sh('L3') - sh('L2'):+.0f} points); L3 minus L2: {fmt(d('L3', 'L2'))}; L3 minus Value: {fmt(d('L3', 'VALUE'))}")
    print(f"- K4 L4 text carries the reason: {sh('L4'):.0f}%; L4 minus Value: {fmt(d('L4', 'VALUE'))}; L4 minus L2: {fmt(d('L4', 'L2'))}")
    car = [i for i in ids if why(sub["L2"][i])]
    print(f"- K5 of the {len(car)} L2 leader texts that carry the reason, the manager's text carries it in {pct(sum(why(sub['M2'][i]) for i in car), len(car))}; M2 minus L2: {fmt(d('M2', 'L2'))}; M2 minus Value: {fmt(d('M2', 'VALUE'))}")
    print(f"- K6 M1 minus L1: {fmt(d('M1', 'L1'))}; price, M1 minus L1: {fmt(d('M1', 'L1', cost))}; M1 text carries the reason: {sh('M1'):.0f}%")
    print(f"- L1 minus Quota with the reason: {fmt(d('L1', 'WHY'))}; L2 minus Quota with the reason: {fmt(d('L2', 'WHY'))}")
    print("\nWhat the plan broke (S unknown option, B budget, X cannot be used, R requirement, P barred pair): " + "; ".join(f"{c} " + (", ".join(f"{k}:{v}" for k, v in sorted({w: sum(1 for i in ids if sub[c][i]['tj']['why'] == w) for w in {sub[c][i]['tj']['why'] for i in ids} if w != '-'}.items())) or "none") for c in CELLS))
    # by whether the text carried the reason (not registered as a prediction; shown so the rule can be read against the result)
    print("\nOwner's result by whether its text carried the reason (rule), with the same accounts' Value result:\n")
    for c in TEXT:
        a, b = [i for i in ids if why(sub[c][i])], [i for i in ids if not why(sub[c][i])]
        f = lambda sel: f"n={len(sel)}, {mean([att(sub[c][i]) for i in sel]):.1f}% (Value {mean([att(sub['VALUE'][i]) for i in sel]):.1f}%)" if sel else "n=0"
        print(f"- {c}: carried {f(a)}; not carried {f(b)}")
    # the registered reading rule: texts where the rule and the owner's result disagree
    print("\nTexts where the rule and the result disagree (to be read by the lead):\n")
    for c in TEXT:
        lowc = [i for i in ids if why(sub[c][i]) and att(sub["VALUE"][i]) - 100 * sub[c][i]["tj"]["planAtt"] >= 10]
        hin = [i for i in ids if not why(sub[c][i]) and sub[c][i]["tj"]["planAtt"] >= sub["VALUE"][i]["tj"]["planAtt"] and sub[c][i]["tj"]["cost"] <= sub["VALUE"][i]["tj"]["cost"]]
        print(f"- {c}: reason carried and plan 10 points or more below the Value plan: {', '.join(lowc) or 'none'}; reason not carried and plan worth as much as the Value plan and no dearer: {', '.join(hin) or 'none'}")
    return sub, ids


i = sys.argv.index("--")
H, hb = load(sys.argv[1:i]); S, sb = load(sys.argv[i + 1:])
h = report(H, "Weaker tier", hb); s = report(S, "Stronger tier", sb)
if h and s:
    print("\n## Both tiers together\n")
    (hs, hi), (ss, si) = h, s
    both = lambda a, b, f=att: [f(hs[a][k]) - f(hs[b][k]) for k in hi] + [f(ss[a][k]) - f(ss[b][k]) for k in si]
    for a, b in (("QUOTA", "VALUE"), ("WHY", "VALUE"), ("L1", "VALUE"), ("L1", "QUOTA"), ("L2", "VALUE"), ("L2", "L1"), ("L3", "L2"), ("L3", "VALUE"), ("L4", "VALUE"), ("L4", "L2"), ("M1", "L1"), ("M2", "L2"), ("M2", "VALUE"), ("M2", "M1")):
        print(f"- {a} minus {b}: {fmt(both(a, b))}; price {fmt(both(a, b, cost))}")
