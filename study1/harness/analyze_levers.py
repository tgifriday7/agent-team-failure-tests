#!/usr/bin/env python3
"""Measures L and M analysis (preregistration/preregistration-addendum-levers.md, sections 2 and 3).

Scoring happened in run_workflow.js. This script only compares cells on paired instances,
with a 10,000-resample bootstrap interval on the paired differences (analyze.boot).
Usage: analyze_levers.py <data dir, study1/data>
"""
import glob, json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

W = sys.argv[1].rstrip("/")
TIERS = ("haiku", "sonnet")
NAME = {"haiku": "weaker", "sonnet": "stronger"}


def load(pattern, keep=lambda r: True):
    """cell -> instance -> run. The instance key is the number, with the size for families that have two."""
    c, bad = defaultdict(dict), 0
    for f in sorted(glob.glob(W + "/" + pattern)):
        d = json.load(open(f))
        for r in load_runs(d):
            if not keep(r):
                continue
            if r.get("bad"):
                bad += 1
                continue
            c[(r["form"], r["cond"])][r["id"].split("-")[1]] = r
    return c, bad


A = lambda r: 100 * r["finalAtt"]
mean = lambda xs: st.mean(xs) if xs else float("nan")


def cell(rs):
    rs = list(rs.values())
    return f"{mean([A(r) for r in rs]):.0f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)}"


def diffs(a, b, f=A, g=None):
    g = g or f
    return [f(a[i]) - g(b[i]) for i in sorted(set(a) & set(b))]


def fmt(d):
    if len(d) < 4:
        return "not enough paired runs"
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{mean(d):+.1f} [{lo:+.1f}, {hi:+.1f}], n={len(d)}, {v}"


# ---------------------------------------------------------------- L part A
print("# Measure L\n\n## Part A, routes to the same need (staged plan, seed 7207, 16 instances)\n")
FN, FNR, PLAIN, FORM, FORMR, PLAINR = ("tg_team", "CLEAN"), ("tg_team", "CLEAN+R2"), ("tg_scope", "CLEAN"), ("tg_scope", "CLEAN+H3"), ("tg_scope", "CLEAN+H3+R1"), ("tg_scope", "CLEAN+R1")
LA = {}
for t in TIERS:
    c, bad = load(f"measureG/g-{t}-*.json")
    c2, b2 = load(f"measureH/h-{t}-g*.json")
    c3, b3 = load(f"measureL/la-{t}-[ab].json")
    c.update(c2); c.update(c3)
    LA[t] = c
    print(f"### {NAME[t].capitalize()} tier ({t})\n")
    if bad or b2 or b3:
        print(f"Runs set aside for a failed call: {bad + b2 + b3}\n")
    print("| Cell | Attainment | Valid plans | Calls a run | From |")
    print("|---|---|---|---|---|")
    for k, n, src in ((FN, "Function, one report, no review", "G"), (FNR, "Function, draft and two reviews", "H"), (PLAIN, "Scope, plain report, no review", "G"),
                      (FORM, "Scope, form, no review", "G"), (FORMR, "Scope, form, one review", "H"), (PLAINR, "Scope, plain report, one review", "L (new)")):
        if c.get(k):
            print(f"| {n} | {cell(c[k])} | {mean([r['calls'] for r in c[k].values()]):.1f} | {src} |")
    if c.get(PLAINR):
        first = lambda r: 100 * r["rounds"][0]["att"]
        print()
        print(f"- L1, plain with review minus form with review: {fmt(diffs(c[PLAINR], c[FORMR]))}")
        print(f"- L2, plain with review minus plain without (measure G's runs): {fmt(diffs(c[PLAINR], c[PLAIN]))}")
        print(f"- Inside the new cell, final plan minus the draft before review: {fmt(diffs(c[PLAINR], c[PLAINR], A, first))}")
        print(f"- The new cell's draft before review: {mean([first(r) for r in c[PLAINR].values()]):.0f}%, valid {sum(1 for r in c[PLAINR].values() if r['rounds'][0]['feasible'])} of {len(c[PLAINR])}. Measure G's plain cell on the same instances: {mean([A(r) for r in c[PLAIN].values()]):.0f}%.")
        print(f"- The new cell's draft minus measure G's plain cell (two draws of the same condition): {fmt(diffs(c[PLAINR], c[PLAIN], first, A))}")
        print(f"- Form with review minus form without (measures H and G): {fmt(diffs(c[FORMR], c[FORM]))}")
        print(f"- Form minus plain, no review (measure G): {fmt(diffs(c[FORM], c[PLAIN]))}")
        print()

# ---------------------------------------------------------------- L part B
print("## Part B, two different needs (account task, seed 7508, accounts 0 to 31)\n")
LB = {}
for t in TIERS:
    c, bad = load(f"measureL/lb-{t}-[ab].json")
    k, _ = load(f"measureK/k-{t}-*.json")
    if not c:
        continue
    LB[t] = c
    V, Q, L1, AV, AQ, A1 = (c[("ts_chain", x)] for x in ("VALUE", "QUOTA", "L1", "AV", "AQ", "A1"))
    same = sum(1 for x in ("VALUE", "QUOTA", "WHY", "L1", "L2", "L3", "L4", "M1", "M2") for i in k[("ts_chain", x)] if abs(k[("ts_chain", x)][i]["finalAtt"] - c[("ts_chain", x)][i]["finalAtt"]) < 1e-9 and k[("ts_chain", x)][i]["tj"]["plan"] == c[("ts_chain", x)][i]["tj"]["plan"])
    print(f"### {NAME[t].capitalize()} tier ({t})\n")
    print(f"Measure K's nine cells rebuilt from its recorded answers inside these runs: {same} of {sum(len(k[('ts_chain', x)]) for x in ('VALUE', 'QUOTA', 'WHY', 'L1', 'L2', 'L3', 'L4', 'M1', 'M2'))} runs give the same plan and the same score as measure K's stored results.\n")
    print("| Cell | Attainment | Valid plans | Price over budget | From |")
    print("|---|---|---|---|---|")
    for n, x, src in (("Specialists, Value objective", V, "K"), ("Specialists, fixed bookings line", Q, "K"), ("Specialists, leader's number-only text", L1, "K"),
                      ("Owner alone, Value objective", AV, "L (new)"), ("Owner alone, fixed bookings line", AQ, "L (new)"), ("Owner alone, leader's number-only text", A1, "L (new)")):
        print(f"| {n} | {cell(x)} | {mean([r['tj']['cost'] for r in x.values()]):.2f} | {src} |")
    info, obj, joint = diffs(V, AV), diffs(V, L1), diffs(V, A1)
    ids = sorted(V)
    print()
    print(f"- Information loss (specialists and Value, minus owner alone and Value): {fmt(info)}")
    print(f"- Objective loss (specialists and Value, minus specialists and the leader's text): {fmt(obj)}")
    print(f"- Joint loss (specialists and Value, minus owner alone and the leader's text): {fmt(joint)}")
    big, bn = (info, "information") if mean(info) >= mean(obj) else (obj, "objective")
    print(f"- Joint loss minus the larger single loss ({bn}), by account: {fmt([j - b for j, b in zip(joint, big)])}")
    print(f"- Joint loss minus the sum of the two single losses, by account: {fmt([j - a - b for j, a, b in zip(joint, info, obj)])}")
    print(f"- With the fixed bookings line in place of the leader's text: objective loss {fmt(diffs(V, Q))}; joint loss {fmt(diffs(V, AQ))}; joint minus sum {fmt([j - a - b for j, a, b in zip(diffs(V, AQ), info, diffs(V, Q))])}")
    print(f"- Owner alone, the leader's text minus Value (the objective loss when no specialist is present): {fmt(diffs(A1, AV))}")
    inv = lambda x: sum(1 for r in x.values() if not r["finalFeasible"])
    print(f"- Invalid plans: specialists {inv(V)}, {inv(Q)}, {inv(L1)} (Value, bookings line, leader's text); owner alone {inv(AV)}, {inv(AQ)}, {inv(A1)}.")
    vv = lambda x, y: [A(x[i]) - A(y[i]) for i in ids if x[i]["finalFeasible"] and y[i]["finalFeasible"]]
    print(f"- On accounts where both plans are valid, owner alone under the leader's text minus owner alone under Value: {fmt(vv(A1, AV))}")
    print()

# ---------------------------------------------------------------- M part A
print("# Measure M\n\n## Part A, the relay of three desks (family TB, seed 5005, 16 instances, three rounds)\n")
PIPE = ("pipeline", "CLEAN")
cellsA = [("Every seat weaker", "measureM/ma-allweak.json"), ("Stronger at desk 1 only", "measureM/ma-desk1.json"), ("Stronger at desk 2 only", "measureM/ma-desk2.json"),
          ("Stronger at the last desk only", "measureM/ma-last.json"), ("Every seat stronger, rerun for this measure", "measureM/ma-allstrong.json"), ("Every seat stronger, tier 2 (carried a relayed line)", "tier2/s-TB.json")]
MA = {}
print("| Cell | Attainment | Valid plans | Rounds worked | Calls a run |")
print("|---|---|---|---|---|")
for n, f in cellsA:
    c, bad = load(f)
    if not c.get(PIPE):
        print(f"| {n} | not run | | | |")
        continue
    MA[n] = c[PIPE]
    rs = list(c[PIPE].values())
    print(f"| {n} | {cell(c[PIPE])} | {mean([len(r['rounds']) for r in rs]):.2f} | {mean([r['calls'] for r in rs]):.1f} |" + (f" ({bad} set aside)" if bad else ""))
print()
weak = MA.get("Every seat weaker")
strong = MA.get("Every seat stronger, rerun for this measure")
if weak and strong:
    gap = diffs(strong, weak)
    print(f"- M1, every seat stronger minus every seat weaker: {fmt(gap)}")
    for n in ("Stronger at desk 1 only", "Stronger at desk 2 only", "Stronger at the last desk only"):
        d = diffs(MA[n], weak)
        print(f"- {n} minus every seat weaker: {fmt(d)}; share of the gap recovered {100 * mean(d) / mean(gap):.0f}%; against every seat stronger: {fmt(diffs(MA[n], strong))}")
    print(f"- Stronger at desk 1 minus stronger at desk 2: {fmt(diffs(MA['Stronger at desk 1 only'], MA['Stronger at desk 2 only']))}")
    print(f"- Stronger at desk 1 minus stronger at the last desk: {fmt(diffs(MA['Stronger at desk 1 only'], MA['Stronger at the last desk only']))}")
    t2 = MA.get("Every seat stronger, tier 2 (carried a relayed line)")
    if t2:
        print(f"- Every seat stronger, this rerun minus tier 2's runs on the same instances: {fmt(diffs(strong, t2))}")
print("\nBy instance (attainment, 0 is an invalid or unfinished plan):\n")
print("| Instance | " + " | ".join(n for n, _ in cellsA if n in MA) + " |")
print("|---|" + "---|" * len(MA))
for i in sorted(weak or {}):
    print(f"| {i} | " + " | ".join(f"{A(MA[n][i]):.0f}" if i in MA[n] else "" for n, _ in cellsA if n in MA) + " |")
print()

# ---------------------------------------------------------------- M part B
print("## Part B, the cut by scope with a plain report, one seat changed\n")
for fam, title, cond, base, key, size in (("TG", "Staged plan (seed 7207)", ("tg_scope", "CLEAN"), "measureG/g-%s-*.json", "tg", None), ("TF", "Portfolio with few crossings (seed 7107)", ("tf_scope", "CLEAN"), "measureE/e-%s-*.json", "tf", "few")):
    keep = lambda r: size is None or r["size"] == size
    hh = load(base % "haiku", keep)[0][cond]
    ss = load(base % "sonnet", keep)[0][cond]
    oh = load(f"measureM/mb-{key}-ownhaiku-teamsonnet.json")[0].get(cond)
    osn = load(f"measureM/mb-{key}-ownsonnet-teamhaiku.json")[0].get(cond)
    print(f"### {title}\n")
    print("| Teams | Owner | Attainment | Valid plans |")
    print("|---|---|---|---|")
    print(f"| weaker | weaker | {cell(hh)} |")
    if osn:
        print(f"| weaker | stronger | {cell(osn)} |")
    if oh:
        print(f"| stronger | weaker | {cell(oh)} |")
    print(f"| stronger | stronger | {cell(ss)} |")
    print()
    gap = diffs(ss, hh)
    print(f"- Gap between the tiers: {fmt(gap)}")
    if oh and osn:
        a, b = diffs(oh, hh), diffs(osn, hh)
        print(f"- Stronger teams with the weaker owner, minus both weaker: {fmt(a)}; share of the gap {100 * mean(a) / mean(gap):.0f}%")
        print(f"- Weaker teams with the stronger owner, minus both weaker: {fmt(b)}; share of the gap {100 * mean(b) / mean(gap):.0f}%")
        print(f"- Stronger teams with the weaker owner, minus weaker teams with the stronger owner: {fmt(diffs(oh, osn))}")
        print(f"- Both stronger minus stronger teams with the weaker owner (what the stronger owner adds to stronger reports): {fmt(diffs(ss, oh))}")
        print(f"- Both stronger minus weaker teams with the stronger owner (what stronger reports add to the stronger owner): {fmt(diffs(ss, osn))}")
        eq = lambda a, b: sum(1 for i in a if i in b and abs(a[i]["finalAtt"] - b[i]["finalAtt"]) < 1e-9)
        print(f"- Not registered. Instances where the owner on the other tier reached the same score as the owner on the reports' own tier: stronger reports {eq(oh, ss)} of {len(oh)}, weaker reports {eq(osn, hh)} of {len(osn)}.")
        print(f"- Not registered. Invalid plans: weaker reports {sum(1 for r in hh.values() if not r['finalFeasible'])} with the weaker owner and {sum(1 for r in osn.values() if not r['finalFeasible'])} with the stronger; stronger reports {sum(1 for r in oh.values() if not r['finalFeasible'])} with the weaker owner and {sum(1 for r in ss.values() if not r['finalFeasible'])} with the stronger.")
    print()

# ---------------------------------------------------------------- M part C
print("## Part C, the chain of measure K with one seat changed (accounts 0 to 31)\n")
K = {t: load(f"measureK/k-{t}-*.json")[0] for t in TIERS}
MC = {"haiku": load("measureM/mc-ownhaiku-leadsonnet-[ab].json")[0], "sonnet": load("measureM/mc-ownsonnet-leadhaiku-[ab].json")[0]}
for x, title in (("L1", "Number-only brief"), ("L2", "Brief with the reason")):
    k = ("ts_chain", x)
    print(f"### {title}\n")
    print("| Leader | Owner | Attainment | Valid plans | Price over budget |")
    print("|---|---|---|---|---|")
    rows = (("weaker", "weaker", K["haiku"][k]), ("stronger", "weaker", MC["haiku"].get(k)), ("weaker", "stronger", MC["sonnet"].get(k)), ("stronger", "stronger", K["sonnet"][k]))
    for a, b, rs in rows:
        if rs:
            print(f"| {a} | {b} | {cell(rs)} | {mean([r['tj']['cost'] for r in rs.values()]):.2f} |")
    print()
    if MC["haiku"].get(k) and MC["sonnet"].get(k):
        print(f"- Weaker owner: the stronger leader's text minus the weaker leader's text: {fmt(diffs(MC['haiku'][k], K['haiku'][k]))}")
        print(f"- Stronger owner: the weaker leader's text minus the stronger leader's text: {fmt(diffs(MC['sonnet'][k], K['sonnet'][k]))}")
        print(f"- Same text from the stronger leader: stronger owner minus weaker owner: {fmt(diffs(K['sonnet'][k], MC['haiku'][k]))}")
        print(f"- Same text from the weaker leader: stronger owner minus weaker owner: {fmt(diffs(MC['sonnet'][k], K['haiku'][k]))}")
        print(f"- Both stronger minus both weaker: {fmt(diffs(K['sonnet'][k], K['haiku'][k]))}")
    print()
