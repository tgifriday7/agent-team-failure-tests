"""Study 2: the registered analysis (study2/preregistration.md, "Analysis").

Reads study2/data/s2-<family>-<tier>-d<draw>.json, parses each with the study 1 parser
(study1/harness/summarize.py), and runs the fourteen primary tests: A1, A2, B1, C1, C2, D1, D2
on each tier. Unit: the problem instance (the account for family C). Sizes (family A) and draws
are averaged within instance after pairing. Two-sided sign-flip permutation test on the
instance-level paired differences (exact for n <= 20, otherwise 200,000 random flips with a fixed
seed). BCa bootstrap interval over instances, 10,000 resamples, fixed seed. Holm across the 14.

Writes study2/results.json and prints a table.
"""
import json
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np
from scipy import stats

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "study1" / "harness"))
from summarize import load_runs  # noqa: E402

DATA = Path(__import__("os").environ.get("STUDY2_DATA", HERE / "data"))
B = 10_000
SEED = 20261207
N_RANDOM_FLIPS = 200_000
TIERS = ("haiku", "sonnet")
DRAWS = ("d1", "d2")

# (id, family, treatment cell, comparison cell, predicted sign per tier; 0 = two-sided, no direction)
TESTS = [
    ("A1", "A", ("tf_scope", "CLEAN"), ("te_team", "CLEAN"), {"haiku": +1, "sonnet": +1}),
    ("A2", "A", ("tf_scope", "CLEAN+H"), ("te_team", "CLEAN"), {"haiku": +1, "sonnet": +1}),
    ("B1", "B", ("tg_scope", "CLEAN"), ("tg_team", "CLEAN"), {"haiku": +1, "sonnet": +1}),
    ("C1", "C", ("ts_chain", "L1"), ("ts_chain", "VALUE"), {"haiku": 0, "sonnet": -1}),
    ("C2", "C", ("ts_chain", "L2"), ("ts_chain", "L1"), {"haiku": 0, "sonnet": +1}),
    ("D1", "D", ("td_team", "G2"), ("td_team", "L0"), {"haiku": -1, "sonnet": -1}),
    ("D2", "D", ("td_shared", "G2"), ("td_team", "G2"), {"haiku": +1, "sonnet": +1}),
]


def load(fam, tier):
    """cell -> {(instance, size, draw): run}, plus counts of runs seen and excluded per cell."""
    cells = defaultdict(dict)
    seen, excl = defaultdict(int), defaultdict(int)
    files = []
    for dr in DRAWS:
        p = DATA / f"s2-{fam}-{tier}-{dr}.json"
        if not p.exists():
            continue
        files.append(p.name)
        for r in load_runs(json.load(open(p))):
            ck = (r["form"], r["cond"])
            seen[ck] += 1
            if r.get("bad"):
                excl[ck] += 1
                continue
            inst = r["id"].split("-")[1]
            cells[ck][(inst, r["size"], dr)] = r
    return cells, seen, excl, files


def paired_instance_diffs(cells, a, b):
    """Pair on (instance, size, draw), then average within instance."""
    A, Bc = cells.get(a, {}), cells.get(b, {})
    grp = defaultdict(list)
    for k in sorted(set(A) & set(Bc)):
        grp[k[0]].append(100 * A[k]["finalAtt"] - 100 * Bc[k]["finalAtt"])
    inst = sorted(grp)
    return np.array([np.mean(grp[i]) for i in inst]), inst, sum(len(v) for v in grp.values())


def signflip_p(d, rng):
    d = np.asarray(d, float)
    n = len(d)
    obs = abs(d.mean())
    if np.allclose(d, 0):
        return 1.0
    if n <= 20:
        signs = np.array(list(product((-1.0, 1.0), repeat=n)))
        null = np.abs((signs * d).mean(axis=1))
        return float(np.mean(null >= obs - 1e-12))
    signs = rng.choice((-1.0, 1.0), size=(N_RANDOM_FLIPS, n))
    null = np.abs((signs * d).mean(axis=1))
    return float((np.sum(null >= obs - 1e-12) + 1) / (N_RANDOM_FLIPS + 1))


def bca(d, seed=SEED):
    d = np.asarray(d, float)
    n = len(d)
    theta = d.mean()
    rng = np.random.default_rng(seed)
    bs = d[rng.integers(0, n, size=(B, n))].mean(axis=1)
    if np.allclose(bs, bs[0]):
        return theta, theta
    prop = (np.sum(bs < theta) + 0.5 * np.sum(bs == theta)) / B
    prop = min(max(prop, 1 / (B + 1)), B / (B + 1))
    z0 = stats.norm.ppf(prop)
    jack = np.array([np.delete(d, i).mean() for i in range(n)])
    jm = jack.mean()
    den = 6 * (np.sum((jm - jack) ** 2) ** 1.5)
    acc = np.sum((jm - jack) ** 3) / den if den > 0 else 0.0
    out = []
    for al in (0.025, 0.975):
        z = stats.norm.ppf(al)
        out.append(float(np.quantile(bs, stats.norm.cdf(z0 + (z0 + z) / (1 - acc * (z0 + z))))))
    return tuple(out)


def holm(ps):
    ps = np.asarray(ps, float)
    order = np.argsort(ps)
    m = len(ps)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj


def cell_mean_by_draw(cells, ck):
    out = {}
    for dr in DRAWS:
        v = [100 * r["finalAtt"] for k, r in cells.get(ck, {}).items() if k[2] == dr]
        out[dr] = (round(float(np.mean(v)), 1), len(v)) if v else None
    return out


def draw_agreement(cells, ck):
    """Correlation between draws of instance-level means (sizes averaged), and share of identical scores."""
    by = defaultdict(lambda: defaultdict(list))
    for k, r in cells.get(ck, {}).items():
        by[k[0]][k[2]].append(100 * r["finalAtt"])
    pairs = [(np.mean(v["d1"]), np.mean(v["d2"])) for v in by.values() if v["d1"] and v["d2"]]
    if len(pairs) < 3:
        return None
    x, y = np.array(pairs).T
    r = float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else None
    return {"n": len(pairs), "r": None if r is None else round(r, 2), "mean_abs_diff": round(float(np.mean(np.abs(x - y))), 1)}


def main():
    rng = np.random.default_rng(SEED)
    data = {(f, t): load(f, t) for f in "ABCD" for t in TIERS}
    rows = []
    for tid, fam, a, b, pred in TESTS:
        for t in TIERS:
            cells, seen, excl, files = data[(fam, t)]
            d, inst, npairs = paired_instance_diffs(cells, a, b)
            if len(d) == 0:
                rows.append({"test": tid, "tier": t, "files": files, "n": 0})
                continue
            flag = [f"{c[0]}|{c[1]}: {excl[c]} of {seen[c]}" for c in (a, b) if seen[c] and excl[c] / seen[c] > 0.05]
            lo, hi = bca(d)
            rows.append({"test": tid, "tier": t, "treatment": "|".join(a), "comparison": "|".join(b), "files": files,
                         "n": len(d), "pairs": npairs, "est": round(float(d.mean()), 1), "lo": round(lo, 1), "hi": round(hi, 1),
                         "p": signflip_p(d, rng), "predicted": pred[t],
                         "means_by_draw": {"|".join(a): cell_mean_by_draw(cells, a), "|".join(b): cell_mean_by_draw(cells, b)},
                         "excluded_flag": flag})
    tested = [r for r in rows if r["n"]]
    for r, adj in zip(tested, holm([r["p"] for r in tested])):
        r["p_holm"] = float(adj)
        s = int(np.sign(r["est"]))
        if r["predicted"] == 0:
            r["verdict"] = ("effect, sign " + ("+" if s > 0 else "-")) if adj < 0.05 else "no clear effect (two-sided, not a failure)"
        else:
            r["verdict"] = "replicates" if (adj < 0.05 and s == r["predicted"]) else ("opposite sign" if adj < 0.05 else "does not replicate")
    complete = len(tested) == 14 and all(len(r["files"]) == 2 for r in tested)

    # secondary: L2 leader texts that carry the reason (amended word rule), and draw agreement on each cell
    sec = {"L2_carries_reason": {}, "draw_agreement": {}}
    for t in TIERS:
        cells = data[("C", t)][0]
        for dr in DRAWS:
            l2 = [r for k, r in cells.get(("ts_chain", "L2"), {}).items() if k[2] == dr]
            if l2:
                k_ = sum(1 for r in l2 if r.get("tj", {}).get("lm", {}).get("ren") or r.get("tj", {}).get("lm", {}).get("need"))
                sec["L2_carries_reason"][f"{t}-{dr}"] = f"{k_} of {len(l2)}"
        for fam, cks in (("A", [("te_team", "CLEAN"), ("tf_scope", "CLEAN"), ("tf_scope", "CLEAN+H"), ("te_ref", "CLEAN")]),
                         ("B", [("tg_ref", "CLEAN"), ("tg_team", "CLEAN"), ("tg_scope", "CLEAN"), ("tg_scope", "CLEAN+H3")]),
                         ("C", [("ts_chain", c) for c in ("VALUE", "L1", "L2")]),
                         ("D", [("td_team", "L0"), ("td_team", "G2"), ("td_shared", "G2")])):
            for ck in cks:
                sec["draw_agreement"][f"{t} {fam} {'|'.join(ck)}"] = draw_agreement(data[(fam, t)][0], ck)

    out = {"complete": complete, "tests": rows, "secondary": sec,
           "method": "instance unit; sizes and draws averaged within instance; two-sided sign-flip (exact n<=20, else 200,000 flips); BCa 10,000; Holm over 14"}
    json.dump(out, open(DATA.parent / "results.json" if "STUDY2_DATA" in __import__("os").environ else HERE / "results.json", "w"), indent=1)
    print(f"complete: {complete}")
    print(f"{'test':5}{'tier':8}{'n':>4}{'est':>8}  {'95% BCa':16}{'p':>9}{'Holm p':>9}  verdict")
    for r in rows:
        if not r["n"]:
            print(f"{r['test']:5}{r['tier']:8}   0  (no data)")
            continue
        print(f"{r['test']:5}{r['tier']:8}{r['n']:>4}{r['est']:>+8.1f}  [{r['lo']:+.1f}, {r['hi']:+.1f}]".ljust(41)
              + f"{r['p']:>9.4f}{r['p_holm']:>9.4f}  {r['verdict']}" + (f"  FLAG {r['excluded_flag']}" if r["excluded_flag"] else ""))
    print(json.dumps(sec, indent=1))


if __name__ == "__main__":
    main()
