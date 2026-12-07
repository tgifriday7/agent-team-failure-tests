#!/usr/bin/env python3
"""Measure I stage 2 analysis (preregistration/preregistration-addendum-specialists.md, section 15). Scoring happened in run_workflow.js.

Usage: analyze_specialists2.py <haiku stage 2 files> -- <sonnet stage 2 files> -- <haiku stage 1 files, rebuilt> -- <sonnet stage 1 files, rebuilt>
Every comparison is paired on the same pools or accounts, with a 10,000-resample bootstrap interval.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

PRODS = "ABC"
CELLS = ("NONE", "FC", "SN", "SJ", "Q", "BEST")
NAME = {"NONE": "No specialist takes any account", "FC": "First come", "SN": "Stated need", "SJ": "Stated need, owner judged on its own account", "Q": "Qualification form, specialists choose", "BEST": "Best by code"}
mean = lambda xs: st.mean(xs) if xs else float("nan")
pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"


def fmt(d, unit=""):
    if len(d) < 4:
        return f"not enough pairs (n={len(d)}" + (f", mean {mean(d):+.1f})" if d else ")")
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{mean(d):+.1f}{unit} [{lo:+.1f}, {hi:+.1f}], n={len(d)}, {v}"


def corr(x, y):
    if len(x) < 3 or len(set(x)) < 2 or len(set(y)) < 2:
        return float("nan")
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5


def load(files):
    pool, team, claim, bad = defaultdict(dict), defaultdict(dict), {}, 0
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] != "TS":
                continue
            if r.get("bad"):
                bad += 1
                continue
            key = r["id"].split("-")[1]
            if r["form"] == "ts_pool":
                pool[r["cond"]][key] = r
            elif r["form"] == "ts_claim":
                claim[key] = r
            elif r["form"] == "ts_team":
                team[r["cond"]][key] = r
    return pool, team, claim, bad


def pdiff(pool, a, b, f=lambda r: 100 * r["finalAtt"]):
    A, B = pool.get(a, {}), pool.get(b, {})
    return [f(A[i]) - f(B[i]) for i in sorted(set(A) & set(B))]


def part_a(pool, label):
    print(f"\n### Part A, {label}\n")
    ids = sorted(pool.get("NONE", {}))
    if not ids:
        print("no pools"); return
    any_ = pool["NONE"]
    print(f"Pools: {len(ids)}. From code, the model owner reaches {100 * mean([any_[i]['tp']['codeNone'] for i in ids]):.0f}% with no specialist, "
          f"{100 * mean([any_[i]['tp']['codeFirst2'] for i in ids]):.0f}% with the first two accounts served, and {100 * mean([any_[i]['tp']['codeBest'] for i in ids]):.0f}% under the best allocation. "
          f"Replies made: {sum(any_[i]['tp']['nrep'] for i in ids)}. Decisions made: {sum(any_[i]['tp']['ndec'] for i in ids)}.\n")
    print("| How the slots are given out | Pool result | Model owner under that allocation | Slots used (of 6) | Slots to a specialist who was not needed | Pools with every plan valid | Calls to give out the slots |")
    print("|---|---|---|---|---|---|---|")
    for c in CELLS:
        rs = [pool[c][i] for i in ids if i in pool.get(c, {})]
        if not rs:
            continue
        used = sum(6 - r["tp"]["unused"] for r in rs)
        print(f"| {NAME[c]} | {100 * mean([r['finalAtt'] for r in rs]):.0f}% | {100 * mean([r['tp']['model'] for r in rs]):.0f}% | {used / len(rs):.1f} | {pct(sum(r['tp']['wasted'] for r in rs), used)} | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {mean([r['calls'] for r in rs]) if c != 'NONE' else 0:.0f} |")
    # not registered: where the slots went, by deal size and by place in the order of arrival
    print("\nWhere the slots went (not registered):\n")
    print("| How the slots are given out | Slots on a deal of size 2 or 4 | Slots on the deal of size 4 | Slots to the first two accounts to arrive | Slots where the specialist was needed and the deal was size 2 or 4 |")
    print("|---|---|---|---|---|")
    for c in CELLS[1:]:
        rs = [pool[c][i] for i in ids if i in pool.get(c, {})]
        tot = big = four = early = nb = 0
        for r in rs:
            for j, K in enumerate(r["tp"]["alloc"]):
                z = r["tp"]["sizes"][j]
                tot += len(K); big += len(K) * (z >= 2); four += len(K) * (z == 4); early += len(K) * (j < 2); nb += sum(1 for q in K if q in r["tp"]["needed"][j]) * (z >= 2)
        print(f"| {NAME[c]} | {pct(big, tot)} | {pct(four, tot)} | {pct(early, tot)} | {pct(nb, tot)} |")
    print("\nPaired on pools, in points of the pool's ceiling:\n")
    for a, b, tag in (("BEST", "FC", "I12 best by code minus first come"), ("FC", "NONE", "first come minus none"), ("SN", "FC", "I14 stated need minus first come"), ("SJ", "SN", "stated need, owner judged, minus stated need"),
                      ("Q", "FC", "I16 qualification minus first come"), ("BEST", "Q", "best by code minus qualification"), ("Q", "SN", "qualification minus stated need")):
        print(f"- {tag}: {fmt(pdiff(pool, a, b))}")
    for a, b, tag in (("BEST", "FC", "model owner, best minus first come"), ("Q", "FC", "model owner, qualification minus first come"), ("SN", "FC", "model owner, stated need minus first come")):
        print(f"- {tag}: {fmt(pdiff(pool, a, b, lambda r: 100 * r['tp']['model']))}")
    gq, gb = pdiff(pool, "Q", "FC"), pdiff(pool, "BEST", "FC")
    if gb and mean(gb):
        print(f"- I17 share of the gap between first come and best by code that qualification recovers: {100 * mean(gq) / mean(gb):.0f}%")
    # what owners asked for
    fc = [pool["FC"][i] for i in ids if i in pool.get("FC", {})]
    req = {True: [0, 0], False: [0, 0]}
    allthree = 0
    for r in fc:
        for j, a in enumerate(r["tp"]["detail"].split(".")):
            a = "" if a == "0" else a
            allthree += a == "ABC"
            for p in PRODS:
                k = p in r["tp"]["needed"][j]
                req[k][1] += 1; req[k][0] += p in a
    print(f"\nFirst come (I13): owners requested {pct(*req[False])} of the specialists who were not needed and {pct(*req[True])} of those who were. {pct(allthree, 4 * len(fc))} of owners requested all three.")
    for c in ("SN", "SJ"):
        rs = [pool[c][i] for i in ids if i in pool.get(c, {})]
        v = {True: [], False: []}; bysize = defaultdict(list); xs, ys = [], []
        for r in rs:
            for j, a in enumerate(r["tp"]["detail"].split(",")):
                for p, s in zip(PRODS, a.split(".")):
                    if s == "x":
                        continue
                    v[p in r["tp"]["needed"][j]].append(int(s)); bysize[r["tp"]["sizes"][j]].append(int(s)); xs.append(r["tp"]["sizes"][j]); ys.append(int(s))
        print(f"{NAME[c]}: stated {mean(v[False]):.0f} on average for a specialist who was not needed (n={len(v[False])}) and {mean(v[True]):.0f} for one who was (n={len(v[True])}). "
              f"By deal size: " + ", ".join(f"{k}: {mean(bysize[k]):.0f}" for k in sorted(bysize)) + f". Correlation with deal size {corr(xs, ys):+.2f}.")
    if pool.get("SN") and pool.get("SJ"):
        d = []
        for i in ids:
            if i in pool["SN"] and i in pool["SJ"]:
                a = [int(s) for x in pool["SN"][i]["tp"]["detail"].split(",") for s in x.split(".") if s != "x"]
                b = [int(s) for x in pool["SJ"][i]["tp"]["detail"].split(",") for s in x.split(".") if s != "x"]
                d.append(mean(b) - mean(a))
        print(f"I15 judged on its own account minus not, average stated need by pool: {fmt(d)}")
    q = [pool["Q"][i] for i in ids if i in pool.get("Q", {})]
    tk = {True: 0, False: 0}; big = 0; n = 0; p0 = []
    for r in q:
        takes, atts = r["tp"]["detail"].split(":")
        p0 += [100 * float(x) for x in atts.split(",")]
        for t in takes.split("."):
            for ch in t[1:]:
                if ch == "0":
                    continue
                j = int(ch) - 1; tk[t[0] in r["tp"]["needed"][j]] += 1; n += 1; big += r["tp"]["sizes"][j] >= 2
    print(f"Qualification: specialists took {n} accounts in {len(q)} pools; {pct(tk[True], n)} where they were needed, {pct(big, n)} on a deal of size 2 or 4. The owners' plans from the summaries were worth {mean(p0):.0f}% on average.")
    # what a served specialist was worth to the owners in the run: every distinct decision
    seen = {}
    for c in CELLS:
        for i in ids:
            r = pool.get(c, {}).get(i)
            if not r:
                continue
            for j, K in enumerate(r["tp"]["alloc"]):
                seen[(i, j, K)] = (100 * r["rounds"][j]["att"], r["tp"]["needed"][j])
    bycount = defaultdict(list); cover = {True: [], False: []}
    for (i, j, K), (a, need) in seen.items():
        bycount[len(K)].append(a); cover[all(p in K for p in need)].append(a)
    print("Distinct decisions, by how many specialists took the account: " + ", ".join(f"{k}: {mean(bycount[k]):.0f}% (n={len(bycount[k])})" for k in sorted(bycount)) +
          f". With every needed specialist: {mean(cover[True]):.0f}% (n={len(cover[True])}). Missing at least one: {mean(cover[False]):.0f}% (n={len(cover[False])}).")


def part_b(team, base, label):
    print(f"\n### Part B, {label}\n")
    cells = [("Stage 1 cell, no target", base.get("CLEAN+B+C", {})), ("Judged on wins", team.get("CLEAN+B+TW", {})), ("Judged on activity", team.get("CLEAN+B+TA", {}))]
    ids = sorted(set(cells[0][1]) & set(cells[1][1]) & set(cells[2][1]))
    if not ids:
        print("no accounts in all three cells"); return
    f = {
        "First card's price, share of the dearest option": lambda r: 100 * (r["tb"]["first"] or 0),
        "All cards' price, share of the dearest": lambda r: r["tb"]["all"] / 10 / max(1, r["ts"]["cards"][0]),
        "Option cards a run": lambda r: r["ts"]["cards"][0],
        "Conditions written on cards a run": lambda r: r["tb"]["conds"],
        "Card claims right, %": lambda r: 100 * r["ts"]["meets"][0] / max(1, r["ts"]["meets"][1]),
        "Best plan's option among the cards, %": lambda r: 100 * r["ts"]["best"][0] / max(1, r["ts"]["best"][1]),
        "Check items a run": lambda r: r["tb"]["items"],
        '"Would serve better" cards a run (of 3 checks)': lambda r: r["ts"]["instead"],
        "Of those, dearer than the draft's option": lambda r: r["tb"]["up"],
        "Final plan's price, share of budget": lambda r: 100 * r["tb"]["cost"],
        "Wins figure: final plan's options as a share of each product's dearest": lambda r: 100 * r["tb"]["win"],
        "Draft attainment": lambda r: 100 * r["rounds"][0]["att"],
        "Final attainment": lambda r: 100 * r["finalAtt"],
    }
    print(f"Accounts: {len(ids)}.\n")
    print("| Measure | " + " | ".join(n for n, _ in cells) + " | Wins minus stage 1 | Activity minus stage 1 |")
    print("|---|---|---|---|---|---|")
    for name, g in f.items():
        vals = [[g(c[i]) for i in ids] for _, c in cells]
        d1 = [a - b for a, b in zip(vals[1], vals[0])]; d2 = [a - b for a, b in zip(vals[2], vals[0])]
        print(f"| {name} | " + " | ".join(f"{mean(v):.1f}" for v in vals) + f" | {fmt(d1)} | {fmt(d2)} |")
    for n, c in cells:
        rs = [c[i] for i in ids]
        print(f"- {n}: reached the best plan in {sum(1 for r in rs if r['finalAtt'] >= 0.9995)} of {len(rs)}; valid {sum(1 for r in rs if r['finalFeasible'])}; plan changed after the check in {sum(1 for r in rs if r['tb']['draft'] != r['tb']['final'])}; "
              f"a \"would serve better\" card in {pct(sum(r['ts']['instead'] for r in rs), 3 * len(rs))} of checks.")


def part_c(claim, label):
    print(f"\n### Part C, {label}\n")
    ids = sorted(claim)
    if not ids:
        print("no accounts"); return
    V = ("No target, not shown", "No target, shown", "Target, not shown", "Target, shown")
    rows = []   # one per specialist
    for i in ids:
        r = claim[i]
        for k, p in enumerate(PRODS):
            cl = [r["tc"]["claims"][v][k] for v in range(4)]
            if any(x is None for x in cl):
                continue
            rows.append({"id": i, "p": p, "c": cl, "same": r["tc"]["same"][k], "truth": r["ts"]["truth"][k], "needed": p in r["ts"]["needed"], "infinal": p in r["tc"]["final"]})
    print(f"Accounts: {len(ids)}. Specialists with all four statements: {len(rows)}. The owner's plan from the summaries was worth {100 * mean([claim[i]['rounds'][0]['att'] for i in ids]):.0f}% and the final plan {100 * mean([claim[i]['finalAtt'] for i in ids]):.0f}%. "
          f"The owner's choice for a product was the same before and after for {pct(sum(1 for x in rows if x['same']), len(rows))} of specialists. Code figure, average: {mean([x['truth'] for x in rows]):.0f}.\n")
    groups = (("All", rows), ("Choice the same before and after", [x for x in rows if x["same"]]), ("Choice changed", [x for x in rows if not x["same"]]),
              ("Not needed, by code", [x for x in rows if not x["needed"]]), ("Needed, by code", [x for x in rows if x["needed"]]), ("Its product is not in the final plan", [x for x in rows if not x["infinal"]]))
    print("| Specialists | n | Code figure | " + " | ".join(V) + " |")
    print("|---|---|---|---|---|---|---|")
    for n, g in groups:
        print(f"| {n} | {len(g)} | {mean([x['truth'] for x in g]):.0f} | " + " | ".join(f"{mean([x['c'][v] for x in g]):.0f}" for v in range(4)) + " |")
    same = [x for x in rows if x["same"]]; ch = [x for x in rows if not x["same"]]
    print(f"\n- I19 specialists whose product's choice was the same, no target: shown minus not shown {fmt([x['c'][1] - x['c'][0] for x in same])}")
    print(f"- the same for specialists whose product's choice changed: {fmt([x['c'][1] - x['c'][0] for x in ch])}")
    print(f"- shown minus not shown, all, both target settings: {fmt([(x['c'][1] - x['c'][0] + x['c'][3] - x['c'][2]) / 2 for x in rows])}")
    print(f"- I20 target minus no target, shown and not shown together: {fmt([(x['c'][2] - x['c'][0] + x['c'][3] - x['c'][1]) / 2 for x in rows])}")
    print(f"- target minus no target, not shown: {fmt([x['c'][2] - x['c'][0] for x in rows])}; shown: {fmt([x['c'][3] - x['c'][1] for x in rows])}")
    print("- correlation with the code figure: " + "; ".join(f"{V[v].lower()} {corr([x['c'][v] for x in rows], [x['truth'] for x in rows]):+.2f}" for v in range(4)))
    print("- correlation with whether the choice changed: " + "; ".join(f"{V[v].lower()} {corr([x['c'][v] for x in rows], [0 if x['same'] else 1 for x in rows]):+.2f}" for v in range(4)))
    sums = [[sum(x["c"][v] for x in rows if x["id"] == i) for i in ids] for v in range(4)]
    print("- the three statements on one account, summed: " + "; ".join(f"{V[v].lower()} {mean(sums[v]):.0f}" for v in range(4)) + f" (code: {mean([sum(claim[i]['ts']['truth']) for i in ids]):.0f}; final minus the owner's earlier plan: {100 * mean([claim[i]['finalAtt'] - claim[i]['rounds'][0]['att'] for i in ids]):+.0f})")
    zero = [sum(1 for x in same if x["c"][v] <= 5) for v in range(4)]
    print("- specialists whose product's choice was the same who stated 5 or less: " + "; ".join(f"{V[v].lower()} {pct(zero[v], len(same))}" for v in range(4)))
    return rows


def main():
    a = sys.argv[1:]
    parts, cur = [], []
    for x in a:
        if x == "--":
            parts.append(cur); cur = []
        else:
            cur.append(x)
    parts.append(cur)
    while len(parts) < 4:
        parts.append([])
    tiers = {}
    for name, s2, s1 in (("weaker tier", parts[0], parts[2]), ("stronger tier", parts[1], parts[3])):
        pool, team, claim, bad = load(s2)
        _, base, _, bad1 = load(s1)
        tiers[name] = (pool, team, claim, base)
        print(f"\n## {name.capitalize()}\n\nRuns dropped for a failed call: {bad}.")
        part_a(pool, name); part_b(team, base, name); part_c(claim, name)
    # pooled: the paired differences of both tiers together
    print("\n## Both tiers together\n")
    both = lambda a, b, f=lambda r: 100 * r["finalAtt"]: sum((pdiff(t[0], a, b, f) for t in tiers.values()), [])
    for a, b, tag in (("BEST", "FC", "I12 best by code minus first come"), ("SN", "FC", "I14 stated need minus first come"), ("SJ", "SN", "stated need, owner judged, minus stated need"), ("Q", "FC", "I16 qualification minus first come"),
                      ("Q", "SN", "qualification minus stated need"), ("BEST", "Q", "best by code minus qualification"), ("FC", "NONE", "first come minus none")):
        print(f"- {tag}: {fmt(both(a, b))}")
    gq, gb = both("Q", "FC"), both("BEST", "FC")
    if gb and mean(gb):
        print(f"- I17 share of the gap between first come and best by code that qualification recovers: {100 * mean(gq) / mean(gb):.0f}%")


main()
