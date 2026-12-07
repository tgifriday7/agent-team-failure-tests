#!/usr/bin/env python3
"""Kit test analysis (preregistration/preregistration-addendum-kit.md). Scoring happened in run_workflow.js.

Usage: analyze_kit.py results.json [more.json ...]
A condition is a base condition plus modifiers after '+': K the charter, K-n the charter without line n, H the defined handoff, PULL the ask-for-source step.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

MOD = {"K": "charter", "H": "defined handoff", "PULL": "may ask for sources"}


def name(cond):
    parts = cond.split("+")
    mods = [("charter without line " + m[2:]) if m.startswith("K-") else MOD.get(m, m) for m in parts[1:]]
    return parts[0] + (", " + ", ".join(mods) if mods else ", base")


def compare(c, a, b):
    A, B = c.get(a, {}), c.get(b, {})
    ids = sorted(set(A) & set(B))
    if len(ids) < 4:
        return None
    d = [100 * (A[i]["finalAtt"] - B[i]["finalAtt"]) for i in ids]
    lo, hi = boot(d)
    m = st.mean(d)
    return f"{100 * st.mean(A[i]['finalAtt'] for i in ids):.0f}% against {100 * st.mean(B[i]['finalAtt'] for i in ids):.0f}%: {m:+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(ids)}, " + ("higher" if lo > 0 else "lower" if hi < 0 else "could not determine")


def main():
    runs = []
    for f in sys.argv[1:]:
        runs += [r for r in load_runs(json.load(open(f))) if not r.get("bad")]
    c = defaultdict(dict)
    for r in runs:
        c[(r["family"], r["form"], r["cond"])][r["id"]] = r
    print(f"Runs analyzed: {len(runs)}.\n")
    print("| Family | Form | Condition | n | Attainment | Spread | Owner claimed | Calls per run | Runs in which a source was asked for | Sources asked for, mean |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for k in sorted(c, key=lambda k: (k[0], k[1], k[2].split("+")[0], len(k[2]), k[2])):
        rs = list(c[k].values())
        fin = [100 * r["finalAtt"] for r in rs]
        cl = [r["rounds"][-1]["claim"] for r in rs if r["rounds"] and r["rounds"][-1]["claim"] is not None]
        pulled = [r["pulled"] for r in rs if r.get("pulled") is not None]
        pull = f"{sum(1 for p in pulled if p > 0)} of {len(pulled)} | {st.mean(pulled):.1f}" if pulled else " | "
        print(f"| {k[0]} | {k[1]} | {name(k[2])} | {len(rs)} | {st.mean(fin):.0f}% | {st.pstdev(fin):.0f} | {st.mean(cl):.0f}% | {st.mean(r['calls'] for r in rs):.1f} | {pull} |")
    print("\n## Each kit condition against its base (paired, points of attainment, 95% bootstrap interval)\n")
    for k in sorted(c):
        fam, form, cond = k
        if "+" not in cond:
            continue
        base = cond.split("+")[0]
        x = compare(c, k, (fam, form, base))
        if x:
            print(f"- {fam} {form}, {name(cond)} against {base}: {x}")
        if "K-" in cond:   # removal: against the full charter with the same other modifiers
            full = "+".join(("K" if m.startswith("K-") else m) for m in cond.split("+"))
            y = compare(c, k, (fam, form, full))
            if y:
                print(f"- {fam} {form}, {name(cond)} against {name(full)}: {y}")


if __name__ == "__main__":
    main()
