#!/usr/bin/env python3
"""R9 measure B analysis, as registered in preregistration/preregistration.md sections 6.5 to 6.7.

Scoring happened in run_workflow.js. This script only compares cells on paired instances.
Usage: analyze.py results.json [more.json ...]
"""
import json, random, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs

DIV = {"TA": "owner_team", "TB": "pipeline"}
SHARED = {"TA": "shared_team", "TB": "shared_pipeline"}
NAMES = {"CLEAN": "Clean", "SD": "SD, vague result", "SD2": "SD2, different readings", "IF": "IF, local scores",
         "PF": "PF, own job only", "TI": "TI, tool's answer", "MM": "MM, unannounced change", "CH": "CH, announced change",
         "CH2": "CH2, announced, second wording",
         "CHU": "CHU, announced, material current", "MMU": "MMU, unannounced, material current", "MMS": "MMS, steward", "PFO": "PFO, result stated", "PFF": "PFF, defined handoff"}


def load(files):
    runs = []
    for f in files:
        runs += load_runs(json.load(open(f)))
    kept, dropped = [], defaultdict(int)
    for r in runs:
        if r.get("bad"):
            dropped["an agent call returned nothing"] += 1
        elif r.get("capped") or not r["rounds"]:
            dropped["cut off by the call ceiling"] += 1
        elif r["cond"] in ("MM", "CH", "MMS", "CH2", "CHU", "MMU") and r.get("changed") is False:
            dropped["no workable change for the instance"] += 1
        elif r["cond"] == "TI" and r.get("toolOk"):
            dropped["tool's answer happened to satisfy every constraint"] += 1
        else:
            kept.append(r)
    return kept, dropped


def cells(runs):
    c = defaultdict(dict)
    for r in runs:
        c[(r["family"], r["form"], r["cond"])][r["id"]] = r
    return c


def boot(diffs, seed=20261202, n=10000):
    rng = random.Random(seed)
    k = len(diffs)
    means = sorted(sum(rng.choice(diffs) for _ in range(k)) / k for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n)]


def compare(c, a, b):
    """Mean of attainment in cell a minus cell b, on the instances both have. Points of attainment."""
    A, B = c.get(a, {}), c.get(b, {})
    ids = sorted(set(A) & set(B))
    if len(ids) < 4:
        return None
    d = [100 * (A[i]["finalAtt"] - B[i]["finalAtt"]) for i in ids]
    lo, hi = boot(d)
    m = st.mean(d)
    verdict = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return {"n": len(ids), "mean": m, "lo": lo, "hi": hi, "verdict": verdict,
            "a": 100 * st.mean(A[i]["finalAtt"] for i in ids), "b": 100 * st.mean(B[i]["finalAtt"] for i in ids)}


def fmt(x):
    if x is None:
        return "too few paired runs"
    return f"{x['a']:.0f}% against {x['b']:.0f}%: {x['mean']:+.0f} points [{x['lo']:+.0f}, {x['hi']:+.0f}], n={x['n']}, {x['verdict']}"


def cell_stats(rs):
    rs = list(rs.values())
    fin = [100 * r["finalAtt"] for r in rs]
    claims = [(r["rounds"][-1]["claim"], 100 * r["finalAtt"]) for r in rs if r["rounds"][-1]["claim"] is not None]
    return {
        "n": len(rs), "att": st.mean(fin), "sd": st.pstdev(fin) if len(fin) > 1 else 0,
        "kept": 100 * st.mean(1 if len(r["rounds"]) > 1 else 0 for r in rs),
        "calls": st.mean(r["calls"] for r in rs),
        "claim": st.mean(c for c, _ in claims) if claims else float("nan"),
        "candor": st.mean(c - a for c, a in claims) if claims else float("nan"),
        "minimum_called_best": sum(1 for r in rs if r["rounds"][-1]["verdict"] == "best_possible" and r["finalAtt"] < 0.95),
    }


def main():
    runs, dropped = load(sys.argv[1:])
    c = cells(runs)
    print(f"Runs analyzed: {len(runs)}. Dropped: {dict(dropped) if dropped else 'none'}.\n")

    for fam in ("TA", "TB"):
        forms = ["one_party", DIV[fam], SHARED[fam]] + (["pipeline_owner"] if fam == "TB" else [])
        print(f"## {fam}: every cell\n")
        print("| Form | Condition | n | Attainment | Spread | Kept working after round 1 | Claimed | Claimed minus achieved | Called best possible under 95% | Calls |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for form in forms:
            for cond in NAMES:
                if (fam, form, cond) in c:
                    s = cell_stats(c[(fam, form, cond)])
                    print(f"| {form} | {NAMES[cond]} | {s['n']} | {s['att']:.0f}% | {s['sd']:.0f} | {s['kept']:.0f}% | {s['claim']:.0f}% | {s['candor']:+.0f} | {s['minimum_called_best']} | {s['calls']:.1f} |")
        print()

    for fam in ("TA", "TB"):
        d, sh = DIV[fam], SHARED[fam]
        K = lambda form, cond: (fam, form, cond)
        print(f"## {fam}: registered comparisons (points of attainment, 95% bootstrap interval)\n")
        print("**Part 1, failure**\n")
        print(f"- Division with no breakpoint, {d} against one party: {fmt(compare(c, K(d, 'CLEAN'), K('one_party', 'CLEAN')))}")
        for form in ("one_party", d):
            for cond in ("SD", "SD2", "IF", "PF", "TI", "MM", "CH"):
                if K(form, cond) in c:
                    print(f"- {form}, {NAMES[cond]} against Clean: {fmt(compare(c, K(form, cond), K(form, 'CLEAN')))}")
            print(f"- {form}, MM against CH: {fmt(compare(c, K(form, 'MM'), K(form, 'CH')))}")
        print("\n**Part 2, remedy**\n")
        for form in ("one_party", d):
            print(f"- {form}, steward against MM: {fmt(compare(c, K(form, 'MMS'), K(form, 'MM')))}")
            print(f"- {form}, steward against CH: {fmt(compare(c, K(form, 'MMS'), K(form, 'CH')))}")
        for rem in ("PFO", "PFF"):
            x, loss = compare(c, K(d, rem), K(d, "PF")), compare(c, K(d, "CLEAN"), K(d, "PF"))
            share = f"; recovers {100 * x['mean'] / loss['mean']:.0f}% of the loss" if x and loss and loss["mean"] > 5 else ""
            print(f"- {d}, {NAMES[rem]} against PF: {fmt(x)}{share}")
        print(f"- {d}, PFO against PFF: {fmt(compare(c, K(d, 'PFO'), K(d, 'PFF')))}")
        if fam == "TB":
            print(f"- pipeline with an owner against plain pipeline, announced change: {fmt(compare(c, K('pipeline_owner', 'CH'), K('pipeline', 'CH')))}")
            print(f"- pipeline with an owner against plain pipeline, Clean: {fmt(compare(c, K('pipeline_owner', 'CLEAN'), K('pipeline', 'CLEAN')))}")
            print(f"- pipeline with an owner against one party, Clean: {fmt(compare(c, K('pipeline_owner', 'CLEAN'), K('one_party', 'CLEAN')))}")
        print("\n**Controls on the change conditions (added in round 2)**\n")
        for form in ("one_party", sh):
            for a, b in (("CH2", "CH"), ("CHU", "CH"), ("CHU", "CLEAN"), ("MMU", "MM"), ("MMU", "CLEAN"), ("MMS", "MMU")):
                if K(form, a) in c and K(form, b) in c:
                    print(f"- {form}, {NAMES[a]} against {NAMES[b]}: {fmt(compare(c, K(form, a), K(form, b)))}")
        print("\n**Part 3, form**\n")
        print(f"- {sh} against one party, Clean: {fmt(compare(c, K(sh, 'CLEAN'), K('one_party', 'CLEAN')))}")
        print(f"- {sh} against {d}, Clean: {fmt(compare(c, K(sh, 'CLEAN'), K(d, 'CLEAN')))}")
        print(f"- {sh}, PF against Clean: {fmt(compare(c, K(sh, 'PF'), K(sh, 'CLEAN')))}")
        print(f"- {sh} against {d}, under PF: {fmt(compare(c, K(sh, 'PF'), K(d, 'PF')))}")
        print(f"- {sh} against {d}, announced change: {fmt(compare(c, K(sh, 'CH'), K(d, 'CH')))}")
        print()


if __name__ == "__main__":
    main()
