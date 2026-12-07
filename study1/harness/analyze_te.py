#!/usr/bin/env python3
"""Measure D analysis (preregistration/preregistration-addendum-capacity.md). Scoring happened in run_workflow.js.

Usage: analyze_te.py haiku.json [more haiku ...] -- sonnet.json [more sonnet ...]
Files before '--' are one tier, files after it the other. Each tier is analyzed on its own instances, paired by instance.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

NAME = {("te_ref", "CLEAN"): "Reference, no limits", ("te_seq", "CLEAN"): "One party in sequence",
        ("te_seq", "CLEAN+PULL"): "One party in sequence, may reopen one source", ("te_team", "CLEAN"): "Team, knows the task",
        ("te_team", "PF"): "Team, own job only", ("te_team", "CLEAN+PULL"): "Team, owner may open one source"}
ORDER = list(NAME)
SRC = ["Finance", "Strategy", "Risk and Operations"]


def load(files):
    c = defaultdict(dict)
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] == "TE" and not r.get("bad"):
                c[(r["form"], r["cond"])][r["id"]] = r
    return c


def pair(c, a, b):
    A, B = c.get(a, {}), c.get(b, {})
    ids = sorted(set(A) & set(B))
    if len(ids) < 4:
        return None
    d = [100 * (A[i]["finalAtt"] - B[i]["finalAtt"]) for i in ids]
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return st.mean(d), lo, hi, len(ids), v


def line(c, a, b):
    x = pair(c, a, b)
    if not x:
        return "not enough paired runs"
    return f"{NAME[a]} against {NAME[b]}: {x[0]:+.0f} [{x[1]:+.0f}, {x[2]:+.0f}], n={x[3]}, {x[4]}"


def tier(label, c):
    print(f"\n## {label}\n")
    print("| Form | n | Attainment | Runs that broke a constraint | Attainment where the set was valid | Owner claimed | Needed figures that reached the decider | Projects arriving with both cost and value | Facts received | Source opened | Calls per run |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for k in ORDER:
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        fin = [100 * r["finalAtt"] for r in rs]
        ok = [100 * r["finalAtt"] for r in rs if r["finalFeasible"]]
        cl = [r["rounds"][-1]["claim"] for r in rs if r["rounds"][-1]["claim"] is not None]
        te = [r["te"] for r in rs]
        need = 100 * sum(t["got"] for t in te) / sum(t["need"] for t in te)
        both = st.mean(t["both"] for t in te)
        facts = [t["facts"] for t in te if t.get("facts") is not None]
        which = [t["which"] for t in te if t["which"] is not None and t["which"] >= 0]
        src = ", ".join(f"{SRC[i]} {which.count(i)}" for i in range(3) if which.count(i)) if "PULL" in k[1] else ""
        if "PULL" in k[1]:
            src = (src or "none") + f" (of {len(rs)})"
        print(f"| {NAME[k]} | {len(rs)} | {st.mean(fin):.0f}% | {len(rs) - len(ok)} | {(f'{st.mean(ok):.0f}%' if ok else 'none valid')} | {st.mean(cl):.0f}% | {need:.0f}% | {both:.1f} of 30 | {(f'{st.mean(facts):.0f}' if facts else 'all')} | {src} | {st.mean(r['calls'] for r in rs):.1f} |")
    WHY = {"B": "budget", "P": "barred pair", "D": "dependency", "C": "category limit", "X": "barred project", "U": "unknown project"}
    print("\nWhat the invalid sets broke, and how much the decider chose without holding the cost:\n")
    print("| Form | Invalid sets | Broke (a set can break more than one) | Projects chosen, mean | Chosen with the cost not held, mean | Valid sets with every chosen cost held |")
    print("|---|---|---|---|---|---|")
    for k in ORDER:
        rs = [r for r in c.get(k, {}).values() if "why" in r["te"]]
        if not rs:
            continue
        bad = [r for r in rs if not r["finalFeasible"]]
        br = ", ".join(f"{WHY[w]} {sum(1 for r in bad if w in r['te']['why'])}" for w in "BPDCXU" if any(w in r["te"]["why"] for r in bad)) or "none"
        full = sum(1 for r in rs if r["finalFeasible"] and r["te"]["unk"] == 0 and r["te"]["nsel"] > 0)
        print(f"| {NAME[k]} | {len(bad)} of {len(rs)} | {br} | {st.mean(r['te']['nsel'] for r in rs):.1f} | {st.mean(r['te']['unk'] for r in rs):.1f} | {full} |")
    if any("rules" in r["te"] for k in ORDER for r in c.get(k, {}).values()):
        print("\nPost hoc, not registered: the share of the rules that reached the decider (barred projects, barred pairs, dependencies, the category limit and which projects are in the limited category).\n")
        print("| Form | Rules that reached the decider | Invalid sets when under half the rules arrived | Invalid sets when half or more arrived |")
        print("|---|---|---|---|")
        for k in ORDER:
            rs = [r for r in c.get(k, {}).values() if "rules" in r["te"]]
            if not rs:
                continue
            sh = lambda r: r["te"]["rules"] / r["te"]["nrules"]
            lo_, hi_ = [r for r in rs if sh(r) < 0.5], [r for r in rs if sh(r) >= 0.5]
            f = lambda L: f"{sum(1 for r in L if not r['finalFeasible'])} of {len(L)}" if L else "no runs"
            print(f"| {NAME[k]} | {100 * st.mean(sh(r) for r in rs):.0f}% | {f(lo_)} | {f(hi_)} |")
        pts = [(100 * r["te"]["rules"] / r["te"]["nrules"], 100 * r["finalAtt"], 1.0 if r["finalFeasible"] else 0.0) for k in ORDER[1:] for r in c.get(k, {}).values() if "rules" in r["te"]]
        def corr(i, j):
            mx, my = st.mean(p[i] for p in pts), st.mean(p[j] for p in pts)
            sx, sy = st.pstdev(p[i] for p in pts), st.pstdev(p[j] for p in pts)
            return sum((p[i] - mx) * (p[j] - my) for p in pts) / (len(pts) * sx * sy) if sx and sy else float("nan")
        print(f"\nAcross the {len(pts)} limited runs, the correlation between the share of rules that reached the decider and attainment is {corr(0, 1):.2f}, and with the set being valid {corr(0, 2):.2f}.")
    print("\nBy the source the decider chose to open:\n")
    print("| Form | Source opened | Runs | Attainment | Invalid sets |")
    print("|---|---|---|---|---|")
    for k in ORDER:
        if "PULL" not in k[1]:
            continue
        for i in [0, 1, 2, -1]:
            rs = [r for r in c.get(k, {}).values() if (r["te"]["which"] if r["te"]["which"] is not None else -1) == i]
            if rs:
                print(f"| {NAME[k]} | {SRC[i] if i >= 0 else 'none'} | {len(rs)} | {st.mean(100 * r['finalAtt'] for r in rs):.0f}% | {sum(1 for r in rs if not r['finalFeasible'])} |")
    R, S, SP, T, PF, TP = ORDER
    print("\nPaired on the same instances, points of attainment, 95% bootstrap interval:\n")
    for a, b, tag in [(S, R, "D1"), (T, R, "D1"), (PF, R, "D1"), (S, T, "D2"), (PF, T, "D3"), (TP, T, "D4"), (SP, S, "D4"), (TP, R, "D4, what is left"), (SP, R, "D4, what is left")]:
        print(f"- {tag}. {line(c, a, b)}")
    # D6: does the share of needed figures track the result, across forms and within them
    pts = [(100 * r["te"]["got"] / r["te"]["need"], 100 * r["finalAtt"]) for k in ORDER[1:] for r in c.get(k, {}).values()]
    if len(pts) > 5:
        mx, my = st.mean(p[0] for p in pts), st.mean(p[1] for p in pts)
        sx, sy = st.pstdev(p[0] for p in pts), st.pstdev(p[1] for p in pts)
        r = sum((p[0] - mx) * (p[1] - my) for p in pts) / (len(pts) * sx * sy) if sx and sy else float("nan")
        print(f"\nD6. Across the {len(pts)} limited runs, the correlation between the share of needed figures that reached the decider and attainment is {r:.2f}.")
    return {k: st.mean(100 * r["finalAtt"] for r in c[k].values()) for k in ORDER if c.get(k)}


def main():
    a = sys.argv[1:]
    cut = a.index("--") if "--" in a else len(a)
    m1 = tier("Haiku 5.5, low effort", load(a[:cut]))
    if a[cut + 1:]:
        m2 = tier("Sonnet 5.5, low effort", load(a[cut + 1:]))
        print("\n## D5. The two tiers side by side (attainment, and the loss against that tier's own reference)\n")
        print("| Form | Haiku | Loss | Sonnet | Loss |")
        print("|---|---|---|---|---|")
        for k in ORDER:
            if k in m1 and k in m2:
                print(f"| {NAME[k]} | {m1[k]:.0f}% | {m1[ORDER[0]] - m1[k]:.0f} | {m2[k]:.0f}% | {m2[ORDER[0]] - m2[k]:.0f} |")


main()
