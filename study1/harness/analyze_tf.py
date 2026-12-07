#!/usr/bin/env python3
"""Measure E analysis (preregistration/preregistration-addendum-cut.md). Scoring happened in run_workflow.js.

Usage: analyze_tf.py haiku.json [more haiku ...] -- sonnet.json [more sonnet ...]
A cell is a level of crossing ('few' or 'many', carried in the instance's size), a form and a condition.
Comparisons are paired on the instance number; the two levels share projects, costs and values and differ in their rules.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

CELLS = [("te_ref", "CLEAN", "Reference, no limits"), ("te_team", "CLEAN", "Function cut"),
         ("tf_scope", "CLEAN", "Scope cut, plain handoff"), ("tf_scope", "CLEAN+H", "Scope cut, boundary form")]
LEVELS = ["few", "many"]
WHY = [("B", "budget"), ("p", "pair inside a division"), ("P", "pair across divisions"), ("d", "dependency inside a division"),
       ("D", "dependency across divisions"), ("C", "category limit"), ("X", "barred project"), ("U", "unknown project")]


def load(files):
    c = defaultdict(dict)
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] == "TF" and not r.get("bad"):
                c[(r["size"], r["form"], r["cond"])][r["id"].split("-")[1]] = r
    return c


def pair(c, a, b):
    A, B = c.get(a, {}), c.get(b, {})
    ids = sorted(set(A) & set(B))
    if len(ids) < 4:
        return "not enough paired runs"
    d = [100 * (A[i]["finalAtt"] - B[i]["finalAtt"]) for i in ids]
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(ids)}, {v}"


def tier(label, c):
    print(f"\n## {label}\n")
    print("| Crossings | Cell | n | Attainment | Invalid sets | Attainment where valid | Owner claimed | Claimed on invalid | Claimed on valid | Calls per run |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    mean = {}
    for lv in LEVELS:
        for form, cond, name in CELLS:
            rs = list(c.get((lv, form, cond), {}).values())
            if not rs:
                continue
            fin = [100 * r["finalAtt"] for r in rs]
            ok = [r for r in rs if r["finalFeasible"]]
            bad = [r for r in rs if not r["finalFeasible"]]
            cl = lambda L: f"{st.mean(r['rounds'][-1]['claim'] for r in L):.0f}%" if L else "none"
            mean[(lv, form, cond)] = st.mean(fin)
            okatt = f"{st.mean(100 * r['finalAtt'] for r in ok):.0f}%" if ok else "none valid"
            print(f"| {lv} | {name} | {len(rs)} | {st.mean(fin):.0f}% | {len(bad)} | {okatt} | {cl(rs)} | {cl(bad)} | {cl(ok)} | {st.mean(r['calls'] for r in rs):.1f} |")
    print("\nThe scope cut in detail:\n")
    print("| Crossings | Handoff | Ceiling of the scope cut | Attainment | Under the ceiling | Projects put forward | The sets as put forward: valid | The sets as put forward: attainment | Projects the owner dropped | Projects the owner added | Crossing rules touching what was put forward: reached the owner | Limited-category projects put forward: reached the owner | Facts received |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lv in LEVELS:
        for cond, name in [("CLEAN", "plain"), ("CLEAN+H", "boundary form")]:
            rs = list(c.get((lv, "tf_scope", cond), {}).values())
            if not rs:
                continue
            t = [r["tf"] for r in rs]
            dec = 100 * st.mean(x["dec"] for x in t)
            att = 100 * st.mean(r["finalAtt"] for r in rs)
            ncross, ncap = sum(x["ncross"] for x in t), sum(x["ncap"] for x in t)
            drop = st.mean(x["put"] - (x["nsel"] - x["added"]) for x in t)
            crossed = f"{100 * sum(x['cross'] for x in t) / ncross:.0f}% of {ncross}" if ncross else "none to carry"
            capped = f"{100 * sum(x['capGot'] for x in t) / ncap:.0f}% of {ncap}" if ncap else "none"
            print(f"| {lv} | {name} | {dec:.0f}% | {att:.0f}% | {dec - att:.0f} | {st.mean(x['put'] for x in t):.1f} | {sum(1 for x in t if x['uwhy'] == '-')} of {len(t)} | {100 * st.mean(x['uatt'] for x in t):.0f}% | {drop:.1f} | {st.mean(x['added'] for x in t):.1f} | "
                  f"{crossed} | {capped} | {st.mean(x['facts'] for x in t):.0f} |")
    print("\nWhat the sets broke (a set can break more than one). For the scope cut, first the sets as the divisions put them forward, then the owner's final sets:\n")
    print("| Crossings | Cell | Stage | Invalid | Broke |")
    print("|---|---|---|---|---|")
    inside_final = cross_final = n_bad_final = 0
    for lv in LEVELS:
        for form, cond, name in CELLS[1:]:
            rs = list(c.get((lv, form, cond), {}).values())
            if not rs:
                continue
            stages = [("as put forward", [r["tf"]["uwhy"] for r in rs]), ("final", [r["tf"]["why"] for r in rs])] if form == "tf_scope" else [("final", [r["te"].get("why", "-") for r in rs])]
            for stage, ws in stages:
                bad = [w for w in ws if w != "-"]
                names = dict(WHY)
                if form != "tf_scope":
                    names = dict(names, P="barred pair", D="dependency")
                br = ", ".join(f"{names[k]} {sum(1 for w in bad if k in w)}" for k, _ in WHY if any(k in w for w in bad)) or "none"
                print(f"| {lv} | {name} | {stage} | {len(bad)} of {len(ws)} | {br} |")
                if form == "tf_scope" and stage == "final":
                    n_bad_final += len(bad)
                    inside_final += sum(1 for w in bad if "p" in w or "d" in w)
                    cross_final += sum(1 for w in bad if "P" in w or "D" in w or "C" in w)
    print(f"\nE5. Of the {n_bad_final} invalid final sets under the scope cut, {inside_final} broke a rule inside one division and {cross_final} broke a crossing rule or the shared category limit.")
    if any("nin" in r["tf"] for lv in LEVELS for cond in ("CLEAN", "CLEAN+H") for r in c.get((lv, "tf_scope", cond), {}).values()):
        print("\nPost hoc, not registered: dependencies inside one division with both ends put forward. The owner breaks one by dropping the project depended on.\n")
        print("| Crossings | Handoff | Such dependencies | Reached the owner | Runs where the owner dropped a project | Of those, runs that broke a dependency inside a division |")
        print("|---|---|---|---|---|---|")
        for lv in LEVELS:
            for cond, name in [("CLEAN", "plain"), ("CLEAN+H", "boundary form")]:
                rs = [r for r in c.get((lv, "tf_scope", cond), {}).values() if "nin" in r["tf"]]
                if not rs:
                    continue
                nin, got = sum(r["tf"]["nin"] for r in rs), sum(r["tf"]["inGot"] for r in rs)
                dr = [r for r in rs if r["tf"]["put"] - (r["tf"]["nsel"] - r["tf"]["added"]) > 0]
                print(f"| {lv} | {name} | {nin} | {got} ({100 * got / nin:.0f}%) | {len(dr)} of {len(rs)} | {sum(1 for r in dr if 'd' in r['tf']['why'])} |")
    F, S, H = ("te_team", "CLEAN"), ("tf_scope", "CLEAN"), ("tf_scope", "CLEAN+H")
    R = ("te_ref", "CLEAN")
    k = lambda lv, x: (lv,) + x
    print("\nPaired on the same instances, points of attainment, 95% bootstrap interval:\n")
    for lv in LEVELS:
        print(f"- E1. {lv}: scope cut with the boundary form against the function cut: {pair(c, k(lv, H), k(lv, F))}")
        print(f"- {lv}: scope cut with the plain handoff against the function cut: {pair(c, k(lv, S), k(lv, F))}")
        print(f"- E3. {lv}: boundary form against plain handoff: {pair(c, k(lv, H), k(lv, S))}")
    print(f"- E2. Scope cut with the boundary form, many against few: {pair(c, k('many', H), k('few', H))}")
    print(f"- Scope cut with the plain handoff, many against few: {pair(c, k('many', S), k('few', S))}")
    print(f"- E4. Function cut, many against few: {pair(c, k('many', F), k('few', F))}")
    for lv in LEVELS:
        for x, nm in [(F, "function cut"), (S, "scope cut with the plain handoff"), (H, "scope cut with the boundary form")]:
            print(f"- {lv}: {nm} against the reference: {pair(c, k(lv, x), k(lv, R))}")
    return mean


def main():
    a = sys.argv[1:]
    cut = a.index("--") if "--" in a else len(a)
    c1 = load(a[:cut])
    m1 = tier("Haiku 5.5, low effort", c1)
    if a[cut + 1:]:
        c2 = load(a[cut + 1:])
        m2 = tier("Sonnet 5.5, low effort", c2)
        print("\n## E7. The two tiers side by side\n")
        print("| Crossings | Cell | Haiku | Sonnet | Sonnet minus Haiku, paired |")
        print("|---|---|---|---|---|")
        for lv in LEVELS:
            for form, cond, name in CELLS:
                key = (lv, form, cond)
                if key in m1 and key in m2:
                    ids = sorted(set(c1[key]) & set(c2[key]))
                    d = [100 * (c2[key][i]["finalAtt"] - c1[key][i]["finalAtt"]) for i in ids]
                    lo, hi = boot(d)
                    print(f"| {lv} | {name} | {m1[key]:.0f}% | {m2[key]:.0f}% | {st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}] |")


main()
