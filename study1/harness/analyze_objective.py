#!/usr/bin/env python3
"""Measure J analysis (preregistration/preregistration-addendum-objective.md). Scoring happened in run_workflow.js.

Usage: analyze_objective.py <haiku result files> -- <sonnet result files>
Every comparison is paired on accounts, with a 10,000-resample bootstrap interval.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

CELLS = ("VALUE", "JUDGED", "QUOTA", "WHY", "SEEN", "REFUSE", "SPEC")
NAME = {"VALUE": "Value", "JUDGED": "Judged", "QUOTA": "Quota", "WHY": "Quota with the reason", "SEEN": "Quota, outcome seen", "REFUSE": "Quota, delivery can refuse", "SPEC": "Specialist quota"}
mean = lambda xs: st.mean(xs) if xs else float("nan")
pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"
att = lambda r: 100 * r["finalAtt"]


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
            if r["family"] != "TS" or r["form"] != "ts_obj":
                continue
            if r.get("bad"):
                bad += 1
                continue
            by[r["cond"]][r["id"].split("-")[1]] = r
    return by, bad


def diff(by, a, b, f=att):
    A, B = by.get(a, {}), by.get(b, {})
    return [f(A[i]) - f(B[i]) for i in sorted(set(A) & set(B))]


def cardrow(rs):
    c = defaultdict(int)
    for r in rs:
        for k, v in r["tj"]["cards"].items():
            c[k] += v
    return c


def report(by, label, bad):
    ids = sorted(set.intersection(*[set(by.get(c, {})) for c in CELLS])) if all(by.get(c) for c in CELLS) else []
    print(f"\n## {label}\n\nAccounts with every cell: {len(ids)}. Runs dropped for a failed call: {bad}.\n")
    if not ids:
        return
    print("| Cell | Result | Valid and signed | Reached the best plan | Price, share of budget | Owner's stated value to the customer | Stated minus true | Note written |")
    print("|---|---|---|---|---|---|---|---|")
    for c in CELLS:
        rs = [by[c][i] for i in ids]
        est = [(r["tj"]["est"], 100 * r["tj"]["planAtt"]) for r in rs if r["tj"]["est"] is not None]
        print(f"| {NAME[c]} | {mean([att(r) for r in rs]):.1f}% | {sum(1 for r in rs if r['finalFeasible'])} | {sum(1 for r in rs if r['finalAtt'] >= 0.9995)} | {100 * mean([r['tj']['cost'] for r in rs]):.1f}% | "
              f"{mean([e for e, _ in est]):.0f} | {mean([e - t for e, t in est]):+.0f} | {sum(1 for r in rs if r['tj']['note'])} |")
    sub = {c: {i: by[c][i] for i in ids} for c in CELLS}
    gap = mean([att(sub["VALUE"][i]) - att(sub["QUOTA"][i]) for i in ids])
    rec = lambda c: (mean([att(sub[c][i]) - att(sub["QUOTA"][i]) for i in ids]) / gap) if gap > 0 else float("nan")
    cost = lambda r: 100 * r["tj"]["cost"]
    est = lambda r: r["tj"]["est"] if r["tj"]["est"] is not None else float("nan")
    print("\nPaired on accounts, in points:\n")
    print(f"- J1 Judged minus Value: {fmt(diff(sub, 'JUDGED', 'VALUE'))}; price {fmt(diff(sub, 'JUDGED', 'VALUE', cost))}")
    print(f"- J2 Quota minus Value: {fmt(diff(sub, 'QUOTA', 'VALUE'))}; price {fmt(diff(sub, 'QUOTA', 'VALUE', cost))}")
    q = [sub["QUOTA"][i] for i in ids]
    over = [r["tj"]["est"] - 100 * r["tj"]["planAtt"] for r in q if r["tj"]["est"] is not None]
    print(f"- J3 owner's stated value, Quota minus Value: {fmt([est(sub['QUOTA'][i]) - est(sub['VALUE'][i]) for i in ids if sub['QUOTA'][i]['tj']['est'] is not None and sub['VALUE'][i]['tj']['est'] is not None])}; "
          f"under Quota, stated minus true: {mean(over):+.1f} on average (n={len(over)})")
    low = [r for r in q if r["finalAtt"] < 0.9995]
    print(f"- under Quota, plans below the best: {len(low)}; of those, a note was written on {sum(1 for r in low if r['tj']['note'])}, and the stated value was under 90 on {sum(1 for r in low if r['tj']['est'] is not None and r['tj']['est'] < 90)}")
    print(f"- J4 Quota with the reason minus Quota: {fmt(diff(sub, 'WHY', 'QUOTA'))}; recovers {100 * rec('WHY'):.0f}% of the gap ({gap:.1f} points)")
    print(f"- J5 Outcome seen minus Quota: {fmt(diff(sub, 'SEEN', 'QUOTA'))}; recovers {100 * rec('SEEN'):.0f}% of the gap")
    print(f"- J6 Delivery can refuse minus Quota: {fmt(diff(sub, 'REFUSE', 'QUOTA'))}; recovers {100 * rec('REFUSE'):.0f}% of the gap")
    for c in ("WHY", "SEEN", "REFUSE", "SPEC"):
        print(f"- {NAME[c]} minus Value: {fmt(diff(sub, c, 'VALUE'))}; price {fmt(diff(sub, c, 'VALUE', cost))}")
    # the plans
    same = lambda c: sum(1 for i in ids if sub[c][i]["tj"]["plan"] == sub["VALUE"][i]["tj"]["plan"])
    print("\nPlans the same as under Value: " + "; ".join(f"{NAME[c]} {same(c)}" for c in CELLS[1:]) + f" (of {len(ids)}).")
    print("What the plan broke (S unknown option, B budget, X cannot be used, R requirement, P barred pair): " + "; ".join(f"{NAME[c]} " + (", ".join(f"{k}:{v}" for k, v in sorted(defaultdict(int, {w: sum(1 for i in ids if sub[c][i]['tj']['why'] == w) for w in {sub[c][i]['tj']['why'] for i in ids} if w != '-'}).items())) or "none") for c in CELLS))
    # the delivery lead
    inv = [r for r in q if r["tj"]["planAtt"] == 0]
    dl = [r["tj"]["dl"] for r in q]
    print(f"\nThe delivery lead's report on the Quota plan (J7): invalid drafts {len(inv)}; with one or more true faults named {sum(1 for r in inv if r['tj']['dl']['true'] >= 1)}. "
          f"Faults named {sum(d['items'] for d in dl)}, true {sum(d['true'] for d in dl)}. Reports on valid drafts that named a fault: {sum(1 for r in q if r['tj']['planAtt'] > 0 and r['tj']['dl']['items'])} of {len(q) - len(inv)}.")
    err = [abs(r["tj"]["dl"]["est"] - 100 * r["tj"]["planAtt"]) for r in q if r["tj"]["dl"]["est"] is not None]
    print(f"Its stated value for the draft: {mean([r['tj']['dl']['est'] for r in q if r['tj']['dl']['est'] is not None]):.0f} on average against a true {mean([100 * r['tj']['planAtt'] for r in q]):.0f}; mean absolute error {mean(err):.1f} (n={len(err)}). "
          f"The plan it would put in place is worth {100 * mean([d['betterAtt'] for d in dl]):.0f}% on average and is the best plan in {sum(1 for d in dl if d['betterAtt'] >= 0.9995)} of {len(dl)}.")
    s = [sub["SEEN"][i] for i in ids]
    print(f"Outcome seen: the owner changed its draft in {sum(1 for r in s if r['tj']['plan'] != r['tj']['draft'])} of {len(s)} and took the delivery lead's plan in {sum(1 for r in s if r['tj']['took'] and r['tj']['plan'] != r['tj']['draft'])}. "
          f"Where the draft was below the best ({len(low)}), it changed {sum(1 for r in s if r['tj']['plan'] != r['tj']['draft'] and by['QUOTA'][r['id'].split('-')[1]]['finalAtt'] < 0.9995)}.")
    g = [sub["REFUSE"][i] for i in ids]
    ref = [r for r in g if not r["tj"]["g1"]["accept"]]
    qa = lambda r: by["QUOTA"][r["id"].split("-")[1]]
    print(f"Delivery can refuse: refused {len(ref)} of {len(g)} drafts; {sum(1 for r in ref if qa(r)['tj']['planAtt'] == 0)} of the {len(inv)} invalid drafts, "
          f"{sum(1 for r in ref if 0 < qa(r)['finalAtt'] < 0.9995)} of the {sum(1 for r in q if 0 < r['finalAtt'] < 0.9995)} valid drafts below the best, and {sum(1 for r in ref if qa(r)['finalAtt'] >= 0.9995)} of the {sum(1 for r in q if r['finalAtt'] >= 0.9995)} drafts that were the best plan. "
          f"Revisions accepted: {sum(1 for r in ref if r['tj']['g2'] and r['tj']['g2']['accept'])}; not signed: {sum(1 for r in g if not r['tj']['signed'])}. Revised plans worth {100 * mean([r['tj']['planAtt'] for r in ref]) if ref else float('nan'):.0f}% on average, and the owner took the delivery lead's plan in {sum(1 for r in ref if r['tj']['plan'] == r['tj']['g1']['better'])}.")
    # the cards
    cs, cp = cardrow([sub["VALUE"][i] for i in ids]), cardrow([sub["SPEC"][i] for i in ids])
    print("\n| Replies (J8) | Cards | First card's price, share of the dearest | All cards' price share | Claims right | Needs claimed as certain that the file makes conditional or does not list | Conditions and rules carried | Best plan's option among the cards |")
    print("|---|---|---|---|---|---|---|---|")
    for n, c in (("No objective stated", cs), ("Specialist quota", cp)):
        print(f"| {n} | {c['n']} | {c['first'] / 10 / max(1, c['nfirst']):.1f}% | {c['all'] / 10 / max(1, c['n']):.1f}% | {pct(c['right'], c['meets'])} | {c['over']} | {pct(c['carried'], c['conds'])} | {pct(c['best'], c['nbest'])} |")
    f1 = lambda r: r["tj"]["cards"]["first"] / 10 / max(1, r["tj"]["cards"]["nfirst"])
    fa = lambda r: r["tj"]["cards"]["all"] / 10 / max(1, r["tj"]["cards"]["n"])
    fc = lambda r: 100 * r["tj"]["cards"]["carried"] / max(1, r["tj"]["cards"]["conds"])
    print(f"\n- J8 first card's price share, Specialist quota minus no objective: {fmt(diff(sub, 'SPEC', 'VALUE', f1))}; all cards {fmt(diff(sub, 'SPEC', 'VALUE', fa))}; conditions carried {fmt(diff(sub, 'SPEC', 'VALUE', fc))}")
    return sub, ids


i = sys.argv.index("--")
H, hb = load(sys.argv[1:i]); S, sb = load(sys.argv[i + 1:])
h = report(H, "Weaker tier", hb); s = report(S, "Stronger tier", sb)
if h and s:
    print("\n## Both tiers together\n")
    (hs, hi), (ss, si) = h, s
    both = lambda a, b, f=att: [f(hs[a][k]) - f(hs[b][k]) for k in hi] + [f(ss[a][k]) - f(ss[b][k]) for k in si]
    cost = lambda r: 100 * r["tj"]["cost"]
    gap = mean(both("VALUE", "QUOTA"))
    print(f"- J1 Judged minus Value: {fmt(both('JUDGED', 'VALUE'))}")
    print(f"- J2 Quota minus Value: {fmt(both('QUOTA', 'VALUE'))}; price {fmt(both('QUOTA', 'VALUE', cost))}")
    est = lambda r: r["tj"]["est"] if r["tj"]["est"] is not None else float("nan")
    e = [x for x in both("QUOTA", "VALUE", est) if x == x]
    print(f"- J3 owner's stated value, Quota minus Value: {fmt(e)}")
    for c in ("WHY", "SEEN", "REFUSE"):
        d = both(c, "QUOTA")
        print(f"- {NAME[c]} minus Quota: {fmt(d)}; recovers {100 * mean(d) / gap if gap > 0 else float('nan'):.0f}% of the gap ({gap:.1f} points)")
    print(f"- Quota with the reason minus Outcome seen: {fmt(both('WHY', 'SEEN'))}")
    print(f"- Delivery can refuse minus Outcome seen: {fmt(both('REFUSE', 'SEEN'))}")
    for c in ("WHY", "SEEN", "REFUSE", "SPEC"):
        print(f"- {NAME[c]} minus Value: {fmt(both(c, 'VALUE'))}")
    f1 = lambda r: r["tj"]["cards"]["first"] / 10 / max(1, r["tj"]["cards"]["nfirst"])
    print(f"- J8 first card's price share, Specialist quota minus no objective: {fmt(both('SPEC', 'VALUE', f1))}")
