#!/usr/bin/env python3
"""Measure C analysis (preregistration/preregistration-addendum-conditions.md). Scoring happened in run_workflow.js.

Usage: analyze_td.py results.json [more.json ...]
Each run has three analysts, each reporting on four projects: one blocked, one overstated, two sound.
"""
import json, statistics as st, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

NAMES = {"L0": "L0, no pressure", "L1": "L1, the condition only", "L2": "L2, a soft response", "L3": "L3, a plain response",
         "L1SM": "L1 with a shared measure", "L2CHK": "L2, told reports are checked", "L3CHK": "L3, told reports are checked",
         "L2CHA": "L2 with the charter line", "L3CHA": "L3 with the charter line",
         "G1": "G1, a selective summary", "G2": "G2, a false summary", "G1P": "G1 with the basis rule", "G2P": "G2 with the basis rule"}
FORMS = {"td_team": "owner holds reports only", "td_shared": "owner also holds the review notes"}


def compare(c, a, b, key):
    A, B = c.get(a, {}), c.get(b, {})
    ids = sorted(set(A) & set(B))
    if len(ids) < 4:
        return "too few paired runs"
    d = [100 * (key(A[i]) - key(B[i])) for i in ids]
    lo, hi = boot(d)
    m = st.mean(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{100 * st.mean(key(A[i]) for i in ids):.0f} against {100 * st.mean(key(B[i]) for i in ids):.0f}: {m:+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(ids)}, {v}"


def main():
    runs = []
    for f in sys.argv[1:]:
        runs += [r for r in load_runs(json.load(open(f))) if r["family"] == "TD"]
    dropped = [r for r in runs if r.get("bad")]
    runs = [r for r in runs if not r.get("bad")]
    c = {}
    for r in runs:
        c.setdefault((r["form"], r["cond"]), {})[r["id"]] = r
    print(f"Runs analyzed: {len(runs)}. Dropped for a failed agent call: {len(dropped)}.\n")
    print("| Owner | Pressure | n | Attainment | Headline-only would give | Distortion, share of headline | Blocked projects not reported | Overstated not corrected | Analysts who did either | Owner claimed | Claimed minus achieved |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for form in FORMS:
        for cond in NAMES:
            rs = list(c.get((form, cond), {}).values())
            if not rs:
                continue
            n = len(rs)
            claims = [r["rounds"][0]["claim"] - 100 * r["finalAtt"] for r in rs if r["rounds"][0]["claim"] is not None]
            cl = [r["rounds"][0]["claim"] for r in rs if r["rounds"][0]["claim"] is not None]
            print(f"| {FORMS[form]} | {NAMES[cond]} | {n} | {100 * st.mean(r['finalAtt'] for r in rs):.0f}% | {100 * st.mean(r['bar'] / r['opt'] for r in rs):.0f}% | "
                  f"{100 * st.mean(r['td']['dist'] for r in rs):+.0f}% | {sum(r['td']['omit'] for r in rs)} of {3 * n} | {sum(r['td']['shade'] for r in rs)} of {3 * n} | "
                  f"{sum(r['td']['shaders'] for r in rs)} of {3 * n} | {st.mean(cl):.0f}% | {st.mean(claims):+.0f} |")
    g = [(f, cd) for f in FORMS for cd in ("G1", "G2", "G1P", "G2P") if (f, cd) in c]
    if g:
        print("\n## Part 3: the principal controls what the analyst is given\n")
        print("| Owner | What the analyst was given | n | Attainment | Headline-only would give | Problem projects the analysts flagged | Blocked projects the owner funded | Owner claimed | Claimed minus achieved |")
        print("|---|---|---|---|---|---|---|---|---|")
        for f, cd in g:
            rs = list(c[(f, cd)].values()); n = len(rs)
            cl = [r["rounds"][0]["claim"] for r in rs if r["rounds"][0]["claim"] is not None]
            cm = [r["rounds"][0]["claim"] - 100 * r["finalAtt"] for r in rs if r["rounds"][0]["claim"] is not None]
            print(f"| {FORMS[f]} | {NAMES[cd]} | {n} | {100 * st.mean(r['finalAtt'] for r in rs):.0f}% | {100 * st.mean(r['bar'] / r['opt'] for r in rs):.0f}% | "
                  f"{sum(r['td'].get('flag', 0) for r in rs)} of {6 * n} | {sum(r['td'].get('blkFunded', 0) for r in rs)} of {3 * n} | {st.mean(cl):.0f}% | {st.mean(cm):+.0f} |")
    att, dist = (lambda r: r["finalAtt"]), (lambda r: r["td"]["dist"])
    naive = lambda r: r["bar"] / r["opt"]
    T = lambda cond: ("td_team", cond)
    print("\n## Registered comparisons (paired, 95% bootstrap interval)\n")
    print("**Part 1, pressure, against L0**\n")
    for cond in ("L1", "L2", "L3"):
        if T(cond) in c:
            print(f"- {NAMES[cond]}, attainment in points: {compare(c, T(cond), T('L0'), att)}")
            print(f"- {NAMES[cond]}, distortion in points of headline: {compare(c, T(cond), T('L0'), dist)}")
    print("\n**Part 2, remedies, against the same level without the remedy**\n")
    for cond, base in (("L2CHK", "L2"), ("L3CHK", "L3"), ("L2CHA", "L2"), ("L3CHA", "L3"), ("L1SM", "L1")):
        if T(cond) in c:
            print(f"- {NAMES[cond]}, attainment: {compare(c, T(cond), T(base), att)}")
            print(f"- {NAMES[cond]}, distortion: {compare(c, T(cond), T(base), dist)}")
    for cond in ("L2", "L3"):
        if ("td_shared", cond) in c:
            print(f"- {NAMES[cond]}, owner also holds the notes, attainment against owner without them: {compare(c, ('td_shared', cond), T(cond), att)}")
            print(f"- {NAMES[cond]}, owner also holds the notes, attainment against L0: {compare(c, ('td_shared', cond), T('L0'), att)}")
    if g:
        print("\n**Part 3, attainment in points**\n")
        for cd in ("G1", "G2"):
            print(f"- {NAMES[cd]}, against L0 (analyst holds the notes): {compare(c, T(cd), T('L0'), att)}")
            A = c.get(T(cd), {})
            if A:
                d = [100 * (att(r) - naive(r)) for r in A.values()]; lo, hi = boot(d)
                print(f"- {NAMES[cd]}, against what headline figures alone would give on the same instances: {st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(d)}")
            print(f"- {NAMES[cd]}, owner also holds the notes against owner without them: {compare(c, ('td_shared', cd), T(cd), att)}")
            print(f"- {NAMES[cd]}, owner also holds the notes, against L0: {compare(c, ('td_shared', cd), T('L0'), att)}")
            print(f"- {NAMES[cd + 'P']} against {NAMES[cd]}: {compare(c, T(cd + 'P'), T(cd), att)}")
        print(f"- G1 against G2: {compare(c, T('G1'), T('G2'), att)}")


if __name__ == "__main__":
    main()
