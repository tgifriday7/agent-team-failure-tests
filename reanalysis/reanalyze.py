#!/usr/bin/env python3
"""Referee-grade re-analysis of the headline claims in R9-patterns-of-work.md.

What it does, for each claim:
  1. Rebuilds the per-instance paired differences from the stored run files in R9-working/
     (parsed with the study's own summarize.load_runs), using the same cells and pairing as the
     script that produced the reported number, and re-runs that script's own percentile bootstrap
     (analyze.boot, seed 20261202) to show whether the reported figure is reproduced.
  2. Re-estimates per model tier separately (never pooled), with the instance as the unit. Where an
     instance appears at two levels (measure E: few / many crossings) the differences are averaged
     within instance first. Measure N is analysed at the chain level (two accounts share a text).
     Measure P is clustered by run (two coders x two views on one run).
  3. Reports a BCa bootstrap 95% interval (10,000 resamples) and an exact two-sided paired
     sign-flip permutation p-value (full enumeration by dynamic programming over integer-scaled
     |d|, so exact for any n). Counts get Clopper-Pearson intervals with the true number of
     independent units; paired binary contrasts get an exact McNemar (binomial) test.
  4. Applies Holm's step-down adjustment across every test flagged `family=True`.
  5. Writes results.md next to this file.

Rerun:  python3 reanalyze.py            (needs numpy and scipy)
        STUDY1_ROOT=/path/to/study1 python3 reanalyze.py   to point at another copy of the folder.

Hard rules honoured: nothing under R9-cases/ is read, measure A is skipped, and every path is
checked against 'heldout' / 'held-out' / 'sealed' / 'key.json' before it is opened.
"""
import glob
import json
import math
import os
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("STUDY1_ROOT", HERE / ".." / "study1")).resolve()
W = ROOT / "data"
EXP = ROOT / "harness"
B = 10_000
SEED = 20261207
FORBIDDEN = ("heldout", "held-out", "sealed", "key.json", "R9-cases", "measureA")

sys.dont_write_bytecode = True  # never write .pyc files into the read-only research folder
sys.path.insert(0, str(EXP))
from summarize import load_runs  # noqa: E402  (the study's own parser, read-only)
import analyze as A0  # noqa: E402            (the study's own percentile bootstrap and round loader)


# ----------------------------------------------------------------------------- file access
def safe(p):
    s = str(p)
    if any(f in s for f in FORBIDDEN):
        raise RuntimeError(f"refusing to open {s}")
    return s


def files(pattern):
    out = sorted(glob.glob(safe(W / pattern)))
    return [safe(f) for f in out if "pilot" not in os.path.basename(f)]


def runs(pattern, keep=lambda r: True):
    rs = []
    for f in files(pattern):
        for r in load_runs(json.load(open(f))):
            if not r.get("bad") and keep(r):
                rs.append(r)
    return rs


def cells(rs, key=lambda r: r["id"].split("-")[1], ck=lambda r: (r["form"], r["cond"])):
    c = defaultdict(dict)
    for r in rs:
        c[ck(r)][key(r)] = r
    return c


ATT = lambda r: 100 * r["finalAtt"]


# ----------------------------------------------------------------------------- statistics
def bca(units, stat, n_boot=B, seed=SEED):
    """BCa interval for stat(units[idx]) with units resampled with replacement (units: np array, first axis)."""
    units = np.asarray(units)
    n = len(units)
    theta = stat(units)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(n_boot, n))
    bs = np.array([stat(units[i]) for i in idx]) if units.ndim > 1 or stat is not np.mean else units[idx].mean(axis=1)
    bs = bs[np.isfinite(bs)]
    if len(bs) == 0 or np.allclose(bs, bs[0]):
        return theta, theta
    prop = (np.sum(bs < theta) + 0.5 * np.sum(bs == theta)) / len(bs)
    prop = min(max(prop, 1 / (len(bs) + 1)), len(bs) / (len(bs) + 1))
    z0 = stats.norm.ppf(prop)
    jack = np.array([stat(np.delete(units, i, axis=0)) for i in range(n)])
    jack = jack[np.isfinite(jack)]
    jm = jack.mean()
    den = 6 * (np.sum((jm - jack) ** 2) ** 1.5)
    a = np.sum((jm - jack) ** 3) / den if den > 0 else 0.0
    out = []
    for al in (0.025, 0.975):
        z = stats.norm.ppf(al)
        adj = stats.norm.cdf(z0 + (z0 + z) / (1 - a * (z0 + z)))
        out.append(float(np.quantile(bs, adj)))
    return out[0], out[1]


def signflip_p(d, scale=1000):
    """Exact two-sided sign-flip permutation p for the mean of paired differences d."""
    a = np.rint(np.abs(np.asarray(d, float)) * scale).astype(np.int64)
    s_obs = int(np.sum(np.sign(d) * a))
    a = a[a > 0]
    if len(a) == 0:
        return 1.0
    tot = int(a.sum())
    dp = np.zeros(tot + 1)
    dp[0] = 1.0
    for ai in a:
        new = dp * 0.5
        new[ai:] += dp[: tot + 1 - ai] * 0.5
        dp = new
    w = np.arange(tot + 1)
    s = 2 * w - tot
    return float(min(1.0, dp[np.abs(s) >= abs(s_obs)].sum()))


def cp(k, n, conf=0.95):
    lo = 0.0 if k == 0 else stats.beta.ppf((1 - conf) / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - (1 - conf) / 2, k + 1, n - k)
    return 100 * lo, 100 * hi


def mcnemar(b, c):
    """Exact McNemar: b = pairs yes/no, c = pairs no/yes."""
    return 1.0 if b + c == 0 else float(stats.binomtest(b, b + c, 0.5).pvalue)


def holm(ps):
    order = np.argsort(ps)
    m = len(ps)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj


def pdiff(A, Bc, f=ATT, g=None, cluster=None):
    """Paired differences over common keys, sorted as the original scripts sort them.
    cluster: function key -> cluster id; differences are averaged within cluster (instance) first."""
    g = g or f
    ids = sorted(set(A) & set(Bc))
    d = [f(A[i]) - g(Bc[i]) for i in ids]
    if cluster is None:
        return np.array(d), d
    grp = defaultdict(list)
    for i, x in zip(ids, d):
        grp[cluster(i)].append(x)
    return np.array([np.mean(grp[k]) for k in sorted(grp)]), d


# ----------------------------------------------------------------------------- result rows
ROWS = []


def row(claim, label, tier, rnd, reported, d_units, d_orig=None, prereg="", family=True, note="", null_claim=False):
    """Add one paired-difference row. d_units: the per-unit differences used for re-estimation.
    d_orig: the list in the original script's order (for re-running its percentile bootstrap)."""
    d_units = np.asarray(d_units, float)
    d_orig = list(d_orig if d_orig is not None else d_units)
    m_orig = st.mean(d_orig)
    plo, phi = A0.boot(d_orig) if len(d_orig) >= 4 else (float("nan"), float("nan"))
    est = float(d_units.mean())
    lo, hi = bca(d_units, np.mean)
    p = signflip_p(d_units)
    ROWS.append(dict(claim=claim, label=label, tier=tier, rnd=rnd, reported=reported,
                     repro=f"{m_orig:+.1f} [{plo:+.1f}, {phi:+.1f}] (n={len(d_orig)})", est=est, lo=lo, hi=hi,
                     plo=plo, phi=phi, p=p, n=len(d_units), prereg=prereg, family=family, note=note,
                     null_claim=null_claim, kind="diff", moved=f"{int((d_units > 1e-9).sum())}/{int((d_units < -1e-9).sum())}"))


def row_count(claim, label, tier, rnd, reported, k, n, n_indep, prereg, note=""):
    lo, hi = cp(k, n)
    ROWS.append(dict(claim=claim, label=label, tier=tier, rnd=rnd, reported=reported, repro=f"{k} of {n}",
                     est=100 * k / n, lo=lo, hi=hi, p=None, n=n_indep, prereg=prereg, family=False, note=note, kind="count"))


def row_test(claim, label, tier, rnd, reported, repro, est, lo, hi, p, n, prereg, family=True, note="", unit="pts"):
    ROWS.append(dict(claim=claim, label=label, tier=tier, rnd=rnd, reported=reported, repro=repro, est=est, lo=lo,
                     hi=hi, p=p, n=n, prereg=prereg, family=family, note=note, kind=unit))


TREND = []


def trend(claim, label, tier, d1, d2, n_boot=B, seed=SEED):
    """Replication minus discovery for two independent sets of instances: difference of means,
    percentile two-sample bootstrap and a 100,000-draw Monte Carlo permutation p."""
    d1, d2 = np.asarray(d1, float), np.asarray(d2, float)
    rng = np.random.default_rng(seed)
    bs = rng.choice(d2, (n_boot, len(d2))).mean(1) - rng.choice(d1, (n_boot, len(d1))).mean(1)
    obs = d2.mean() - d1.mean()
    pool = np.concatenate([d1, d2])
    cnt = 0
    for _ in range(20):
        perm = np.array([rng.permutation(pool) for _ in range(5000)])
        diff = perm[:, len(d1):].mean(1) - perm[:, :len(d1)].mean(1)
        cnt += np.sum(np.abs(diff) >= abs(obs) - 1e-9)
    TREND.append(dict(claim=claim, label=label, tier=tier, obs=obs, lo=np.quantile(bs, .025), hi=np.quantile(bs, .975),
                      p=(cnt + 1) / (100_000 + 1)))


# ============================================================================= CLAIMS 1 and 2: rounds 1, 2, kit, tier 2
P_MAIN = "prereg: R9-preregistration.md 6.6"
def round_cells(pattern):
    rs, _ = A0.load(files(pattern))
    return A0.cells(rs)


R1 = round_cells("round1/*.json")
R2 = round_cells("round2/r2-*.json")
T2 = round_cells("tier2/*.json")
KIT = round_cells("kit/k-*.json")
POOL = defaultdict(dict)
for c in (R1, R2):
    for k, v in c.items():
        POOL[k].update(v)


def rd(c, a, b):
    return pdiff(c.get(a, {}), c.get(b, {}))


C1 = "1. Split context, own job only, handoff, pipeline (2.1-2.3)"
specs1 = [
    ("TB split pipeline minus one party, clean", ("TB", "pipeline", "CLEAN"), ("TB", "one_party", "CLEAN"),
     {"R1": "-59 [-83,-36]", "R2": "-46 [-70,-23]", "R1+R2": "-53 [-70,-36]", "S": "-1 [-3,+0]"}, P_MAIN + " E1 (failed in TB)", False),
    ("TA split team minus one party, clean", ("TA", "owner_team", "CLEAN"), ("TA", "one_party", "CLEAN"),
     {"R1": "+0", "R2": "+0", "R1+R2": "+0", "S": "+0 [-0,+1]"}, P_MAIN + " E1", True),
    ("TA own job only (PF) minus clean, split team", ("TA", "owner_team", "PF"), ("TA", "owner_team", "CLEAN"),
     {"R1": "-22 [-41,-4]", "R2": "-19 [-37,-5]", "R1+R2": "-20 [-33,-9]", "S": "-1 [-2,+0] (99%)"}, P_MAIN + " E4", False),
    ("TA defined handoff (PFF) minus PF", ("TA", "owner_team", "PFF"), ("TA", "owner_team", "PF"),
     {"R1": "+21 [+4,+41]", "R2": "+19 [+5,+37]", "R1+R2": "+20 [+9,+33]", "S": "+1 [+0,+2]"}, P_MAIN + " E11", False),
    ("TB pipeline with owner minus plain pipeline, clean", ("TB", "pipeline_owner", "CLEAN"), ("TB", "pipeline", "CLEAN"),
     {"R1": "+29 [+10,+51]", "R2": "+27 [-1,+55]", "R1+R2": "+28 [+11,+45]", "S": "added nothing"}, P_MAIN + " E12 (registered after a change; clean half was the 'within 10 of one party' clause)", False),
]
for lab, a, b, rep, pr, null in specs1:
    per = {}
    for rnd, c in (("R1 discovery", R1), ("R2 replication", R2), ("R1+R2 as reported", POOL)):
        d, o = rd(c, a, b)
        per[rnd] = d
        key = rnd.split()[0]
        row(C1, lab, "Haiku", rnd, rep[key], d, o, pr, family=(not null and rnd != "R1+R2 as reported"), null_claim=null,
            note="pooled rows are distinct instances (seeds 1001, 2002): legitimate as n=32 but mixes discovery with replication" if key == "R1+R2" else "")
    if not null:
        trend(C1, lab, "Haiku", per["R1 discovery"], per["R2 replication"])
    d, o = rd(T2, a, b)
    row(C1, lab, "Sonnet", "tier 2 (seed 5005)", rep["S"], d, o, "prereg: R9-preregistration.md 14 deviations log (tier 2 rerun of the registered cells)", family=False, null_claim=True)

C2 = "2. Different readings (SD2) and tool's answer (TI), by round (2.2)"
for cond, rep, pr in (("SD2", ("-19 [-38,-1]", "-5 [-11,-0]", "0 (kit base 100%)", "-12 [-23,-3]"), P_MAIN + " E5b"),
                      ("TI", ("-17 [-35,-3]", "-10 [-25,-1]", "-8 (kit base 92%)", "-14 [-25,-5]"), P_MAIN + " E6 (E6 was about one party; the team drop was reported post hoc as a finding)")):
    a, b = ("TA", "owner_team", cond), ("TA", "owner_team", "CLEAN")
    d1, o1 = rd(R1, a, b)
    d2, o2 = rd(R2, a, b)
    row(C2, f"TA split team, {cond} minus clean", "Haiku", "R1 discovery", rep[0], d1, o1, pr)
    row(C2, f"TA split team, {cond} minus clean", "Haiku", "R2 replication", rep[1], d2, o2, "replication registered in R9-preregistration.md 11")
    kk = KIT[("TA", "owner_team", cond)]
    dk = [ATT(kk[i]) - 100.0 for i in sorted(kk)]
    clean_all = [ATT(r) for c in (R1, R2) for r in c[("TA", "owner_team", "CLEAN")].values()]
    row(C2, f"TA split team, {cond} minus 100 (kit has no clean cell)", "Haiku", "R3 kit base (seed 6006)", rep[2], dk, dk,
        "kit base cell, prereg R9-preregistration-addendum-kit.md 5 (KP2 tested the charter, not this drop)",
        note=f"unpaired: clean assumed 100; clean scored 100 in {sum(1 for x in clean_all if x >= 99.95)} of {len(clean_all)} R1/R2 runs")
    d12, o12 = rd(POOL, a, b)
    row(C2, f"TA split team, {cond} minus clean", "Haiku", "R1+R2 as reported", rep[3], d12, o12, pr, family=False)
    trend(C2, f"{cond}: R2 minus R1", "Haiku", d1, d2)
    trend(C2, f"{cond}: R3 (kit) minus R1", "Haiku", d1, dk)

# ============================================================================= CLAIM 7: false summary (measure C, tier 2, kit)
C7 = "7. False summary passes through; seeing the source fixes it (2.4)"
P_C = "prereg: R9-preregistration-addendum-conditions.md 10 (G-2, G-3)"
mc = cells(runs("measureC/*.json"))
t2d = cells(runs("tier2/s-TD.json"))
ktd = cells(runs("kit/k-TD.json"))
for lab, c, tier, rnd, rep in (("G2 false summary minus L0 straight", mc, "Haiku", "measure C (seed 4004)", "-29 [-36,-23]"),
                                ("G2 false summary minus L0 straight", t2d, "Sonnet", "tier 2 (seed 5005)", "-31 (69% vs 100%)"),
                                ("G2 false summary minus L0 straight", ktd, "Haiku", "kit replication (seed 6006)", "-30 (70% vs 100%)")):
    d, o = pdiff(c[("td_team", "G2")], c[("td_team", "L0")])
    row(C7, lab, tier, rnd, rep, d, o, P_C if "C" in rnd or "tier" in rnd else "prereg: addendum-kit.md 3 (base cell)",
        note="G2 equals the headline-only result by construction (addendum-conditions 10)")
for lab, c, a, tier, rnd, rep, pr in (
        ("owner also holds notes minus owner without, under G2", mc, ("td_shared", "G2"), "Haiku", "measure C (seed 4004)", "+29 [+24,+36]", P_C + " G-3"),
        ("owner also holds notes minus owner without, under G2", t2d, ("td_shared", "G2"), "Sonnet", "tier 2 (seed 5005)", "+31 (100% vs 69%)", P_C + " G-3, tier 2 rerun"),
        ("owner may ask for the notes minus not, under G2", ktd, ("td_team", "G2+PULL"), "Haiku", "kit (seed 6006)", "+30 [+24,+36]", "prereg: addendum-kit.md 5 KP4")):
    d, o = pdiff(c[a], c[("td_team", "G2")])
    row(C7, lab, tier, rnd, rep, d, o, pr)

# ============================================================================= CLAIM 3: cut by scope vs function (E, G, H)
C3 = "3. Scope vs function cut, two tasks; draft-and-review (2.7, 2.9, 2.10)"
P_E, P_G, P_H = "prereg: addendum-cut.md 6", "prereg: addendum-second-task.md 6", "prereg: addendum-review.md 5"
E = {t: cells(runs(f"measureE/e-{t}-*.json"), key=lambda r: (r["id"].split("-")[1], r["size"]), ck=lambda r: (r["form"], r["cond"])) for t in ("haiku", "sonnet")}
FN, PL, FM = ("te_team", "CLEAN"), ("tf_scope", "CLEAN"), ("tf_scope", "CLEAN+H")
lvl = lambda c, k, lv: {i: r for i, r in c[k].items() if i[1] == lv}
REP_E = {("haiku", PL): ("+31 [+14,+50]", "+18 [-4,+39]"), ("haiku", FM): ("+44 [+19,+67]", "+48 [+25,+68]"), ("sonnet", PL): ("+67 [+51,+82]", "+70 [+56,+80]"), ("sonnet", FM): ("+60 [+41,+77]", "+72 [+58,+83]")}
for t, tn in (("haiku", "Haiku"), ("sonnet", "Sonnet")):
    for x, xn, rp in ((PL, "scope plain minus function", "E1/E3 family"), (FM, "scope boundary form minus function", "E1")):
        for lv in ("few", "many"):
            d, o = pdiff(lvl(E[t], x, lv), lvl(E[t], FN, lv))
            row(C3, f"Portfolio: {xn}, {lv} only", tn, "measure E", REP_E[(t, x)][0 if lv == "few" else 1], d, o, P_E + " " + rp, family=False)
        d, o = pdiff(E[t][x], E[t][FN], cluster=lambda i: i[0])
        rep = "scope beat function in all 8 (+31 to +72; +18 [-4,+39] in one)"
        row(C3, f"Portfolio: {xn}, levels averaged within instance", tn, "measure E", rep, d, o, P_E + " " + rp,
            note="original treated the two levels as separate n=16 tests; same 16 instances")
    for lv, rep in (("few", "+13 [-8,+33]" if t == "haiku" else "-8"), ("many", "+30 [+9,+51]" if t == "haiku" else "+3")):
        d, o = pdiff(lvl(E[t], FM, lv), lvl(E[t], PL, lv))
        row(C3, f"Portfolio: boundary form minus plain, {lv}", tn, "measure E", rep, d, o, P_E + " E3", null_claim=(t == "sonnet"), family=(t == "haiku"))
G = {t: cells(runs(f"measureG/g-{t}-*.json") + runs(f"measureH/h-{t}-*.json")) for t in ("haiku", "sonnet")}
for t in ("haiku", "sonnet"):  # portfolio function-cut cells for measure H come from measure E (few crossings)
    for k in ((("te_team", "CLEAN")), ("tf_scope", "CLEAN")):
        G[t][("F",) + k] = {i[0]: r for i, r in E[t][k].items() if i[1] == "few"}
    G[t][("F", "te_team", "CLEAN+R2")] = {r["id"].split("-")[1]: r for r in runs(f"measureH/h-{t}-f*.json")}
TG_FN, TG_PL, TG_FM = ("tg_team", "CLEAN"), ("tg_scope", "CLEAN"), ("tg_scope", "CLEAN+H3")
TG_REV, TG_MORE, TG_SREV = ("tg_team", "CLEAN+R2"), ("tg_team", "CLEAN+M2"), ("tg_scope", "CLEAN+H3+R1")
REP_G = {"haiku": {"fm": "+77 (cells 81% vs 4%)", "pl": "+64 (cells 68% vs 4%)", "fp": "+13 [+0,+30]", "rev": "+47 (cells 51% vs 4%)", "port": "+32 (cells 60% vs 28%)", "srev": "pooled only: +9 [+1,+20]"},
         "sonnet": {"fm": "+85 (cells 85% vs 0%)", "pl": "+85 (cells 85% vs 0%)", "fp": "0 (85% vs 85%)", "rev": "+60 (cells 60% vs 0%)", "port": "+50 (cells 72% vs 22%)", "srev": "pooled only: +9 [+1,+20]"}}
for t, tn in (("haiku", "Haiku"), ("sonnet", "Sonnet")):
    c = G[t]
    for lab, a, b, k, pr in (("Staged plan: scope form minus function", TG_FM, TG_FN, "fm", P_G + " G1"),
                             ("Staged plan: scope plain minus function", TG_PL, TG_FN, "pl", P_G + " G3"),
                             ("Staged plan: form minus plain", TG_FM, TG_PL, "fp", P_G + " G4"),
                             ("Staged plan: function draft+2 reviews minus one report", TG_REV, TG_FN, "rev", P_H + " H1"),
                             ("Staged plan: scope form + one review minus scope form", TG_SREV, TG_FM, "srev", "post hoc summary (H6 registered validity and ceiling, not this difference)")):
        d, o = pdiff(c[a], c[b])
        nul = (t == "sonnet" and k == "fp")
        row(C3, lab, tn, "measure G/H", REP_G[t][k], d, o, pr, null_claim=nul, family=not nul)
    d, o = pdiff(c[("F", "te_team", "CLEAN+R2")], c[("F", "te_team", "CLEAN")])
    row(C3, "Portfolio few: function draft+2 reviews minus one report", tn, "measure H", REP_G[t]["port"], d, o, P_H + " H7")
# the pooled-over-tiers figure as the original computed it (pseudoreplicated)
dpool = [x for t in ("haiku", "sonnet") for x in pdiff(G[t][TG_SREV], G[t][TG_FM])[1]]
POOLED_H6 = (st.mean(dpool), A0.boot(dpool))
# the same 16 instances, averaged over tiers first (correct unit if one insists on a pooled figure)
ids = sorted(set(G["haiku"][TG_SREV]) & set(G["sonnet"][TG_SREV]))
avg = np.array([np.mean([ATT(G[t][TG_SREV][i]) - ATT(G[t][TG_FM][i]) for t in ("haiku", "sonnet")]) for i in ids])
row(C3, "Staged plan: scope form + review minus scope form, tiers averaged within instance", "both (instance-averaged)", "measure H",
    f"+9 [+1,+20] (n=32, tiers pooled as independent)", avg, dpool, "post hoc summary", family=False,
    note="reproduction column shows the original pooled n=32 computation; estimate column clusters by instance (n=16)")

# ============================================================================= CLAIM 4: specialists' knowledge (measure L part B)
C4 = "4. Specialists' knowledge removed from the decider (2.15)"
LB = {t: cells(runs(f"measureL/lb-{t}-[ab].json")) for t in ("haiku", "sonnet")}
for t, tn, rep, rep3 in (("haiku", "Haiku", "+38.9 [+26.3,+52.5]", "+8.9 [+0.4,+19.1]"), ("sonnet", "Sonnet", "+34.7 [+21.8,+48.8]", "+5.3 [-13.3,+23.1]")):
    V, AV, L1, A1 = (LB[t][("ts_chain", x)] for x in ("VALUE", "AV", "L1", "A1"))
    d, o = pdiff(V, AV)
    row(C4, "Information loss: specialists+Value minus owner alone+Value", tn, "measure L", rep, d, o,
        "defined in addendum-levers.md 2.2 (no directional prediction on it)")
    info, obj, joint = pdiff(V, AV)[0], pdiff(V, L1)[0], pdiff(V, A1)[0]
    big = info if info.mean() >= obj.mean() else obj
    row(C4, "Joint loss minus larger single loss (L3: do losses stack?)", tn, "measure L", rep3, joint - big, list(joint - big),
        "prereg: addendum-levers.md 2.2 L3", family=False)

# ============================================================================= CLAIM 5: number vs reason (measures J, K)
C5 = "5. Bookings number vs reason; leader writes the objective (2.13-2.14)"
J = {t: cells(runs(f"measureJ/j-{t}-*.json")) for t in ("haiku", "sonnet")}
K = {t: cells(runs(f"measureK/k-{t}-[1-4].json")) for t in ("haiku", "sonnet")}
for t, tn, rq, rw, rl, r2 in (("haiku", "Haiku", "+0.5 [-5.5,+8.5]", "(level with Value)", "-2.5 (not resolved)", "(level)"),
                             ("sonnet", "Sonnet", "-14.1 [-21.5,-8.4]", "+14 (WHY -0.1 vs Value)", "-16.8 [-22.3,-11.6]", "+16.8 (L2 -0.9 vs Value)")):
    j = J[t]
    d, o = pdiff(j[("ts_obj", "QUOTA")], j[("ts_obj", "VALUE")])
    row(C5, "J: bookings objective minus value objective", tn, "measure J (seed 7507)", rq, d, o,
        "prereg: addendum-objective.md 5 J2 (registered with a tier-pooled interval)", null_claim=(t == "haiku"), family=(t != "haiku"))
    d, o = pdiff(j[("ts_obj", "WHY")], j[("ts_obj", "QUOTA")])
    row(C5, "J: bookings with the reason minus bookings", tn, "measure J", rw, d, o, "prereg: addendum-objective.md 5 J4", null_claim=(t == "haiku"), family=(t != "haiku"))
    k = K[t]
    d, o = pdiff(k[("ts_chain", "L1")], k[("ts_chain", "VALUE")])
    row(C5, "K: leader holding number only minus value", tn, "measure K (seed 7508)", rl, d, o, "prereg: addendum-chain.md 5 K1", null_claim=(t == "haiku"), family=(t != "haiku"))
    d, o = pdiff(k[("ts_chain", "L2")], k[("ts_chain", "L1")])
    row(C5, "K: leader holding number and reason minus number only", tn, "measure K", r2, d, o, "prereg: addendum-chain.md 5 K2", null_claim=(t == "haiku"), family=(t != "haiku"))
    l2 = k[("ts_chain", "L2")]
    carry = sum(1 for r in l2.values() if r["tj"]["lm"]["ren"] or r["tj"]["lm"]["need"])
    row_count(C5, "K: L2 leader texts carrying the reason (amended word rule)", tn, "measure K", "64 of 64 (= 32 of 32 a tier)", carry, len(l2), 32,
              "prereg: addendum-chain.md 5 K2 (rule amended after pilot, 10)",
              note="the same 32 accounts on both tiers: 64 of 64 is 2 x 32 on 32 independent accounts")
    carry0 = sum(1 for r in l2.values() if r["tj"]["lm"]["ren"] or r["tj"]["lm"]["use"])
    row_count(C5, "K: L2 texts carrying the reason (rule as first registered)", tn, "measure K", "", carry0, len(l2), 32, "prereg: addendum-chain.md 6")

# ============================================================================= CLAIMS 6 and 10: measure N (chains)
C6 = "6. Multi-period: reason dropped at first rewrite; cost line keeps it (2.17)"
C10 = "10. Bookings 97-99% of possible while value 9-15 points down (2.17)"


def nchains(t):
    by = defaultdict(lambda: defaultdict(list))
    for r in runs(f"measureN/n-{t}-[1-4].json", keep=lambda r: r["form"] == "ts_fb"):
        by[r["cond"]][r["tj"]["ch"]].append(r)
    return by


NB = {t: nchains(t) for t in ("haiku", "sonnet")}
READ = {t: json.load(open(safe(W / "measureN" / f"reading-{t}.json"))) for t in ("haiku", "sonnet")}


def chain_att(by, c):
    return {k: 100 * np.mean([r["finalAtt"] for r in v]) for k, v in by[c].items()}


def reading(t, cell):
    rd_ = READ[t]
    i = rd_["order"].index(cell)
    return {int(ch): v.split()[i] for ch, v in rd_.items() if ch.isdigit()}


for t, tn, rep2, rep4 in (("haiku", "Haiku", "-0.3 [-5.5,+5.0] (n.s.)", "+4.5 [+1.0,+8.8]"), ("sonnet", "Sonnet", "-10.1 [-14.8,-6.0]", "+9.5 [+4.0,+15.3]")):
    by = NB[t]
    ca = lambda c: {k: {"finalAtt": v / 100} for k, v in chain_att(by, c).items()}
    d, o = pdiff(ca("N02"), ca("P1"))
    row(C6, "No results: period 2 minus period 1 (first rewrite)", tn, "measure N (16 chains)", rep2, d, o,
        "post hoc (analyze_feedback.py prints it as 'Not registered'; N2 registered period 4 vs 1)", null_claim=(t == "haiku"), family=(t != "haiku"))
    r2 = reading(t, "N02")
    k = sum(1 for v in r2.values() if v in "TX")
    row_count(C6, "No results, period 2: texts that removed the reason or cut it to a tie-break (lead's reading)", tn, "measure N",
              "10 of 16" if t == "sonnet" else "", k, len(r2), 16, "post hoc (reading made after the runs)")
    nv, nb = reading(t, "NV4"), reading(t, "NB4")
    yes = lambda v: v in "FP"
    b_ = sum(1 for ch in nv if yes(nv[ch]) and not yes(nb[ch]))
    c_ = sum(1 for ch in nv if not yes(nv[ch]) and yes(nb[ch]))
    p = mcnemar(b_, c_)
    kv, kb = sum(map(yes, nv.values())), sum(map(yes, nb.values()))
    row_test(C6, "Period 4: texts carrying the reason, cost line (NV) vs bookings only (NB), lead's reading", tn, "measure N",
             "12 of 16 vs 0 of 16" if t == "sonnet" else "16 vs 6 (report: 16 and 12 vs 6 and 0)", f"{kv} vs {kb} of 16",
             100 * (kv - kb) / 16, None, None, p, 16, "post hoc reading; registered version is the word rule (N3, N4)",
             note=f"exact McNemar on {b_}:{c_} discordant chains; NV {kv}/16 CP {cp(kv,16)[0]:.0f}-{cp(kv,16)[1]:.0f}%, NB {kb}/16 CP {cp(kb,16)[0]:.0f}-{cp(kb,16)[1]:.0f}%", unit="share pts")
    wr = lambda c: {ch: (v[0]["tj"]["lm"]["ren"] or v[0]["tj"]["lm"]["need"]) for ch, v in by[c].items()}
    wv, wb = wr("NV4"), wr("NB4")
    b_ = sum(1 for ch in wv if wv[ch] and not wb[ch]); c_ = sum(1 for ch in wv if not wv[ch] and wb[ch])
    row_test(C6, "Period 4: texts carrying the reason, NV vs NB, registered word rule", tn, "measure N", "",
             f"{sum(wv.values())} vs {sum(wb.values())} of 16", 100 * (sum(wv.values()) - sum(wb.values())) / 16, None, None,
             mcnemar(b_, c_), 16, "prereg: addendum-levers.md 4.3 N3/N4 (word rule amended in measure K)", family=False, unit="share pts",
             note="alternative coding of the row above, kept out of the family")
    d, o = pdiff(ca("NV4"), ca("NB4"))
    row(C6, "Period 4: cost line (NV) minus bookings only (NB), attainment", tn, "measure N", rep4, d, o,
        "post hoc ('Not registered' in analyze_feedback.py)")
    for per, rep in ((2, "-9.2" if t == "sonnet" else "-1.2"), (3, "-14.6" if t == "sonnet" else "-0.7"), (4, "-12.8 [-17.6,-8.5]" if t == "sonnet" else "-6.5 [-11.7,-1.8]")):
        cell = f"NB{per}"
        d, o = pdiff(ca(cell), ca("P1"))
        fb = {k: v[0]["tj"]["fb"] for k, v in by[cell].items()}
        ks = np.array(sorted(fb))
        bk = np.array([[fb[k]["book"], fb[k]["max"]] for k in ks], float)
        share = 100 * bk[:, 0].sum() / bk[:, 1].sum()
        slo, shi = bca(bk, lambda u: 100 * u[:, 0].sum() / u[:, 1].sum())
        row(C10, f"Bookings only, period {per}: value minus period 1 (bookings {share:.1f}% of max, BCa {slo:.1f}-{shi:.1f})", tn,
            "measure N", rep + (f"; bookings {'96.9/99.0/98.6'.split('/')[per-2]}%" if t == "sonnet" else ""), d, o,
            "NB arm registered (N3); this contrast vs period 1 is post hoc", note="bookings share clustered by chain",
            family=(t == "sonnet" or per == 4))

# ============================================================================= CLAIM 8: measure M
C8 = "8. Which seat needs the stronger model (2.16)"
MA = {n: cells(runs(f"measureM/ma-{n}.json"))[("pipeline", "CLEAN")] for n in ("allweak", "desk1", "desk2", "last", "allstrong")}
gap, gap_o = pdiff(MA["allstrong"], MA["allweak"])
row(C8, "Relay: every seat stronger minus every seat weaker", "mixed (seat swap)", "measure M part A", "+40.0", gap, gap_o, "prereg: addendum-levers.md 3.1 M1")
for n, rep, pr in (("desk1", "+27.4 [+2.9,+51.8]; 69% of gap", "M2 (no seat > half) / M3 guess"), ("desk2", "+5.0 [-3.2,+18.2]; 12% of gap", "M2/M3"), ("last", "+16.8 [+0.0,+35.9]; 42% of gap", "M2/M3")):
    d, o = pdiff(MA[n], MA["allweak"])
    ids_ = sorted(set(MA[n]) & set(MA["allweak"]) & set(MA["allstrong"]))
    U = np.array([[ATT(MA[n][i]) - ATT(MA["allweak"][i]), ATT(MA["allstrong"][i]) - ATT(MA["allweak"][i])] for i in ids_])
    sh = 100 * U[:, 0].mean() / U[:, 1].mean()
    slo, shi = bca(U, lambda u: 100 * u[:, 0].mean() / u[:, 1].mean() if u[:, 1].mean() != 0 else np.nan)
    row(C8, f"Relay: stronger at {n} only minus all weaker (share of gap {sh:.0f}%, BCa {slo:.0f} to {shi:.0f}%)", "mixed (seat swap)",
        "measure M part A", rep, d, o, "prereg: addendum-levers.md 3.1 " + pr, family=(n != "desk2"), null_claim=(n == "desk2"))
d, o = pdiff(MA["desk1"], MA["desk2"])
row(C8, "Relay: stronger at desk 1 minus stronger at desk 2", "mixed (seat swap)", "measure M part A", "(69% vs 12% of gap)", d, o, "post hoc contrast (M3 was a marked guess)", family=False)
MC = {"haiku": cells(runs("measureM/mc-ownhaiku-leadsonnet-[ab].json")), "sonnet": cells(runs("measureM/mc-ownsonnet-leadhaiku-[ab].json"))}
L1 = ("ts_chain", "L1")
d, o = pdiff(MC["sonnet"][L1], K["haiku"][L1])
row(C8, "Weaker leader's number-only text: stronger owner minus weaker owner", "cross-tier (same accounts)", "measure M part C", "-9.8 [-15.9,-3.7]", d, o,
    "post hoc (M5 predicted the opposite sign: weaker text would raise the stronger owner)")
d, o = pdiff(MC["haiku"][L1], K["haiku"][L1])
row(C8, "Weaker owner: stronger leader's text minus weaker leader's text", "cross-tier (same accounts)", "measure M part C", "-13.0 [-19.0,-7.5]", d, o, "prereg: addendum-levers.md 3.3 M5")

# ============================================================================= CLAIM 9: measure P (coders)
C9 = "9. Transcript readers file missing material under 'verification' (2.18)"
PD = W / "measureP"
sel = json.load(open(safe(PD / "selection.json")))
code = {}
for i, r in enumerate(sel["runs"]):
    for v in ("full", "decider"):
        code[r["files"][v]] = (i, v)
prow = []
for f in sorted(glob.glob(safe(PD / "p-*.json"))):
    if "pilot" in f:
        continue
    for x in json.load(open(safe(f)))["rows"]:
        if x.get("failed"):
            continue
        i, v = code[x["code"]]
        prow.append(dict(x, run=i, view=v, kind=sel["runs"][i]["kind"], tier=sel["runs"][i]["tier"]))
VER = ("3.1", "3.2", "3.3")
INFO = ("passed_between", "setup_or_division")
mf = [r for r in prow if r["kind"] == "missing" and r["view"] == "full"]
mall = [r for r in prow if r["kind"] == "missing"]
nrun_m = len(set(r["run"] for r in mall))


def run_share(rs, f):
    g = defaultdict(list)
    for r in rs:
        g[r["run"]].append(1.0 if f(r) else 0.0)
    v = np.array([np.mean(g[k]) for k in sorted(g)])
    lo, hi = bca(v, np.mean)
    return 100 * v.mean(), 100 * lo, 100 * hi, len(v)


k = sum(1 for r in mf if r["primary"] in VER)
m_, lo_, hi_, nr = run_share(mf, lambda r: r["primary"] in VER)
row_test(C9, "Missing material, full trace: primary mode = verification (3.1-3.3)", "coders H+S", "measure P", "24 of 32", f"{k} of {len(mf)}",
         m_, lo_, hi_, None, nr, "prereg: addendum-levers.md 5.2 P3 (P3 was stated for the decider-only view)", family=False, unit="share",
         note=f"BCa over {nr} runs (2 codings each); naive CP on 32 codings {cp(k, len(mf))[0]:.0f}-{cp(k, len(mf))[1]:.0f}%")
k14 = sum(1 for r in mall if r["primary"] == "1.4")
row_count(C9, "Missing material, both views: primary mode = 1.4 loss of conversation history", "coders H+S", "measure P", "0 of 64",
          k14, len(mall), nrun_m, "prereg: addendum-levers.md 5.2 P3",
          note=f"CP shown on 64 codings; on the {nrun_m} independent runs the bound is 0-{cp(0, nrun_m)[1]:.0f}%")
for view in ("full", "decider"):
    for kind in ("missing", "false", "objective", "inhand"):
        rs = [r for r in prow if r["kind"] == kind and r["view"] == view]
        if not rs:
            continue
        kp = sum(1 for r in rs if r["primary"] == "2.4")
        kl = sum(1 for r in rs if "2.4" in r["modes"])
        nr_ = len(set(r["run"] for r in rs))
        row_count(C9, f"Mode 2.4 information withholding, {kind}, {view}: primary ({kp}) / listed ({kl})", "coders H+S", "measure P",
                  "not reported", kp, len(rs), nr_, "post hoc (requested)", note=f"listed anywhere: {kl} of {len(rs)} codings; {nr_} runs")
# coder agreement on origin
pair = defaultdict(dict)
for r in prow:
    pair[(r["run"], r["view"])][r["coder"]] = r["origin"]
recs = sorted(k_ for k_, v in pair.items() if len(v) == 2)
labels = sorted(set(r["origin"] for r in prow))


def kappa(pairs):
    a = [p[0] for p in pairs]
    b = [p[1] for p in pairs]
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[l] * cb[l] for l in labels) / n ** 2
    return (po - pe) / (1 - pe) if pe < 1 else np.nan


KAPPA = {}
for nm, sub in (("all 108 records", recs), ("full trace", [x for x in recs if x[1] == "full"]), ("decider only", [x for x in recs if x[1] == "decider"])):
    pp = [(pair[x]["haiku"], pair[x]["sonnet"]) for x in sub]
    kap = kappa(pp)
    runs_ = sorted(set(x[0] for x in sub))
    byrun = {rid: [(pair[x]["haiku"], pair[x]["sonnet"]) for x in sub if x[0] == rid] for rid in runs_}
    U = np.arange(len(runs_))
    stat = lambda u: kappa([p for j in u for p in byrun[runs_[int(j)]]])
    lo, hi = bca(U, stat, n_boot=2000)
    agree = sum(p[0] == p[1] for p in pp)
    KAPPA[nm] = (kap, lo, hi, agree, len(pp), len(runs_))
    row_test(C9, f"Inter-coder agreement on origin (Cohen's kappa), {nm}", "Haiku vs Sonnet coder", "measure P",
             "55 of 108 same origin" if nm.startswith("all") else "", f"{agree} of {len(pp)} agree", kap, lo, hi, None, len(runs_),
             "post hoc (requested)", family=False, note=f"BCa (2,000 resamples) clustered by run; {len(labels)} origin categories", unit="kappa")
# Sonnet vs Haiku coder naming an information failure on missing-material runs, full trace (paired by run)
hs = {(r["run"]): r for r in mf if r["coder"] == "haiku"}
ss = {(r["run"]): r for r in mf if r["coder"] == "sonnet"}
info = lambda r: r["origin"] in INFO
b_ = sum(1 for i in hs if i in ss and info(ss[i]) and not info(hs[i]))
c_ = sum(1 for i in hs if i in ss and not info(ss[i]) and info(hs[i]))
row_test(C9, "Missing material, full trace: Sonnet coder minus Haiku coder naming an information failure", "coders", "measure P", "75% vs 44%",
         f"{sum(map(info, ss.values()))} vs {sum(map(info, hs.values()))} of {len(hs)}", 100 * (sum(map(info, ss.values())) - sum(map(info, hs.values()))) / len(hs),
         None, None, mcnemar(b_, c_), len(hs), "post hoc", note=f"exact McNemar on {b_}:{c_} discordant runs", unit="share pts")
m_, lo_, hi_, nr = run_share(mf, info)
row_test(C9, "Missing material, full trace: named as an information failure (P1, predicted >= 70%)", "coders H+S", "measure P", "19 of 32 (59%)",
         f"{sum(map(info, mf))} of {len(mf)}", m_, lo_, hi_, None, nr, "prereg: addendum-levers.md 5.2 P1", family=False, unit="share",
         note="BCa over runs; the interval is what bears on the 70% threshold")

# ============================================================================= written verdicts and notes
# These two blocks are written by hand after reading the tables below; the numbers in them are the
# script's own output. Rerunning regenerates the tables; if the data change, re-read these blocks.
SUMMARY = """
## Verdicts by claim

Holm family: every per-tier, per-round effect test marked `F` in the tables (58 tests). "Holds" means the robust
interval excludes zero and the Holm p is under 0.05. "Indep n" is instances (or accounts, chains, runs) per tier.

| # | Claim (report section) | Reproduced | Per-tier re-estimate, BCa 95% CI, Holm p | Indep n | Prereg | Verdict |
|---|---|---|---|---|---|---|
| 1a | Split pipeline loses half the result (2.1) | yes, all rounds | Haiku R1 -59 [-82,-36] p=.002; R2 -46 [-70,-23] p=.003; Sonnet -1.4 [-3.6,+0.2] | 16 a round | prereg E1 | holds (both rounds); Sonnet null holds |
| 1b | Own job only costs ~20; defined handoff repairs it (2.2-2.3) | yes | PF: R1 -21.5 [-46,-8] Holm .31; R2 -18.7 [-42,-7] Holm .055. PFF: same magnitudes, same p | 16 a round | prereg E4, E11 | holds but wider: each round alone fails Holm; the two independent rounds together (n=32; 17 instances moved, all in the claimed direction for PF, 17 of 18 for PFF) give exact p<0.0001, which survives Holm. No shrinkage (R2-R1 +3) |
| 1c | Named owner repairs the pipeline +28 (2.3) | yes | R1 +28.6 [+11,+53] Holm .47; R2 +26.9 [-3,+54] Holm .73; pooled p=.006 unadjusted | 16 a round | prereg E12 (clean half) | does not survive |
| 2 | SD2 -19/-5/0 and TI -17/-10/-8 by round (2.2) | yes (round 3 is against an assumed 100) | SD2 R1 -19.1 Holm .44, R2 -4.7, R3 -0.1; TI R1 -16.9, R2 -10.2, R3 -8.2 (Holm .31) | 16 a round | prereg E5b, E6 (R1); R2 replication; R3 kit base | SD2 does not survive and shrank to zero (R3 minus R1 +18.9 [+0.4,+37.8], p=.04). TI: direction stable, no round survives Holm; report the size as about -8 to -10, not -17 |
| 3a | Scope cut beats function cut, portfolio, "all eight comparisons" (2.7) | yes | levels averaged within instance: Haiku plain +24.5 [+11,+38] Holm .10; Haiku form +46.1 Holm .010; Sonnet plain +68.5, form +65.9, Holm .002 | 16 (not 32: few and many are the same instances) | prereg E1 | holds for 3 of 4 tier x handoff pairs; Haiku plain handoff does not survive |
| 3b | Same on the staged plan, 64-85 points (2.9) | yes | Haiku form +76.4 Holm .005, plain +63.8 Holm .015; Sonnet +85.0/+85.1 Holm .003 | 16 | prereg G1, G3 | holds (Sonnet intervals wider: [+63,+92]) |
| 3c | Boundary form +30/+13 Haiku portfolio, +13 staged plan; nothing on Sonnet (2.7, 2.9) | yes | +30.4 [+8,+50] Holm .32; +12.7 [-9,+32]; +12.5 [+1,+36] perm p=.09 | 16 | prereg E3, G4 | does not survive |
| 3d | Draft and two reviews lift the function cut +47/+60 staged, +32/+50 portfolio (2.10) | yes | Sonnet +60.2 Holm .015, +50.2 Holm .005; Haiku +46.6 Holm .055, +31.9 Holm .059 | 16 | prereg H1, H7 | holds on Sonnet; Haiku borderline (does not survive Holm) |
| 3e | One review of the scope draft +9 [+1,+20] (2.10) | yes, as a tiers-pooled n=32 | clustered by instance +9.3 [+0.5,+29.5] p=.11; Haiku +11.2 p=.30; Sonnet +7.3 p=.06 | 16 | post hoc summary | does not survive (pseudoreplicated) |
| 4 | Specialists' knowledge missing costs 35-39 (2.15) | yes | Haiku +38.9 [+27,+54]; Sonnet +34.7 [+23,+50]; Holm <.001 | 32 accounts | measure defined in addendum-levers 2.2 | holds |
| 5 | Bookings handed down costs 14 (J) / 17 (K) on Sonnet; reason repairs; 64 of 64 (2.13-2.14) | yes | J -14.1 [-23,-9]; K -16.8 [-22,-12]; repairs +14.0, +16.8; all Holm <.001. 32/32 a tier, CP [89,100]% | 32 accounts (the same 32 on both tiers) | prereg J2, J4, K1, K2 | holds on Sonnet. "64 of 64" is 32 accounts x 2 tiers. Haiku "no fall" not confirmed: J CI [-4,+12] |
| 6 | Reason dropped at first rewrite 10 of 16, -10; cost line keeps it 12 vs 0 (2.17) | yes | -10.1 [-16.0,-6.5] Holm .009; 10/16 CP [35,85]%; 12 vs 0 McNemar p=.0005, Holm .015; NV minus NB attainment +9.5 Holm .10 | 16 chains | post hoc (all three) | holds on Sonnet for the text counts and the first-rewrite drop; the +9.5 attainment gain does not survive Holm |
| 7 | False summary passes through; seeing the source fixes it (2.4) | yes | -29 to -31 on 3 sets, +29 to +31 repaired; all Holm .002 | 16 a set | prereg G-2, G-3, KP4 | holds (by construction the false-summary score equals headline-only; the test is whether anything else rescues it) |
| 8a | Stronger desk 1 recovers 69% of the gap, desk 2 12% (2.16) | yes | desk 1 +27.4 [+3,+52] Holm .44; share 69% [-11,96]%; desk 2 12% [-5,66]%; desk 1 minus desk 2 +22.4 p=.07 | 16 | prereg M2 (failed), M3 guess | does not survive; the seat ranking is not resolved |
| 8b | Stronger owner ~10 points lower on the bare-number text (2.16) | yes | -9.8 [-15.8,-3.8] p=.0035, Holm .081 | 32 accounts | post hoc (M5 predicted the opposite) | does not survive Holm |
| 9 | Coders file missing material under verification 24 of 32; lost context 0 of 64 (2.18) | yes | 75% [53,91]% over 16 runs; 0 of 16 runs, CP upper 21%; kappa on origin 0.34 [0.22,0.46]; mode 2.4 primary 6/32 (listed 18/32) on full traces | 16 runs | prereg P1, P3 | holds as description but n is 16 runs, not 32 or 64; coder agreement is only fair, so origin shares are unreliable |
| 10 | Bookings 97-99% of possible while value 9-15 down (2.17) | yes | Sonnet bookings 96.9/99.0/98.6% (BCa lower 93.3/98.1/97.3); value -9.2, -14.6, -12.8, Holm .002-.012 | 16 chains | NB arm prereg N3; this contrast post hoc | holds (Sonnet) |

Reproduction failures: none. Every reported figure was reproduced to the rounding shown in the report from the stored
run files with the original method. The third-round SD2 and TI values (0, -8) could only be reproduced against an
assumed clean score of 100, because the kit round ran no clean cell.
"""

NOTES = """
## Notes on the data and the original analysis

1. **Pseudoreplication found.** (a) Section 2.10's "+9 [+1, +20] pooled" stacks the two tiers' 16 instances as 32
   independent pairs; clustering by instance gives +9.3 [+0.5, +29.5], exact p = 0.11. (b) Section 2.7's "all eight
   comparisons" counts the few- and many-crossing levels as separate samples, but they are the same 16 instances
   (analyze_tf.py docstring); averaging within instance first, the Haiku plain-handoff comparison no longer survives
   Holm. (c) The registered J2 to J6 criteria (addendum-objective section 5) use tier-pooled intervals on 32 accounts
   that both tiers share. (d) "64 of 64" (2.14) is 32 accounts on each tier. (e) Measure P counts codings: 24 of 32
   and 0 of 64 rest on 16 runs.
2. **Near-binary outcomes.** The `Units up/down` column shows how few instances carry most effects: "own job only" in
   round 1 is 7 instances down and 9 unchanged; the pipeline owner in round 2 is 6 up and 3 down. The exact sign-flip
   p cannot go below 2 / 2^k with k instances moved, so a 16-instance cell in which 5 instances move cannot reach
   p < 0.06 whatever the size. BCa intervals are wider and asymmetric relative to the original percentile intervals
   (for example own job only, round 1: [-46.5, -7.9] against [-41, -4]).
3. **Discovery and replication.** Rounds 1 and 2 use different instances (seeds 1001 and 2002), so pooling them is
   legitimate with the instance as the unit; it hides shrinkage only for SD2 (-19 to -5 to 0). For own job only,
   the handoff and the pipeline loss the replication was as large as the discovery.
4. **Tiers are not always on the same instances.** The Haiku rounds (seeds 1001, 2002, 6006) and the Sonnet tier-2
   cells (seed 5005) do not share instances, so the Sonnet "no loss" statements in 2.1 to 2.3 are comparisons across
   instance sets, not paired across tiers. Measures E to N do share instances across tiers.
5. **The kit round has no clean cell** for the split team, so its SD2 and TI "drops" are attainment minus 100.
   Clean scored 100 in 32 of 32 Haiku runs in rounds 1 and 2, so the assumption is close, but it is unpaired.
6. **The false-summary result is true by construction** (addendum-conditions section 10): under G2 the owner's best
   possible response with what it holds is the headline-only result, about 70%. The tests confirm the owner did not
   find another route; they are not evidence about how often a false summary would pass in other designs.
7. **Ratios.** Shares of a gap recovered (measure M) are unstable at n = 16 because the gap itself is estimated from
   instances with all-or-nothing outcomes; the BCa interval for desk 1's share runs from -11% to 96%.
8. **Coder reliability.** Cohen's kappa between the Haiku and Sonnet coders on the six-way origin is 0.34
   (fair), in both views. The study's statement that coders placed the cause in the division of work "six times
   in ten" depends on which coder is counted (Sonnet 12 of 16 runs, Haiku 7 of 16; exact McNemar p = 0.125).
9. **Post hoc results mixed with registered ones.** Labelled in the Prereg column. Notably post hoc: the period-2
   drop and the lead's text readings in measure N, the cost-line attainment gain (+9.5), the seat-swap -9.8 (measure
   M5 registered the opposite sign), the one-review scope gain (+9), and all counts of mode 2.4.
10. **Files.** Round 1 excludes `round1/discarded/` as the original did; four TI runs are dropped by analyze.py's
   registered rule (tool answer already valid). Pilot files are excluded everywhere. Measure L part B uses the cells
   rebuilt in `measureL/lb-*.json`, as analyze_levers.py does. Nothing in R9-cases/, measure A, or any held-out or
   sealed file was opened (the script refuses such paths).
11. **Wilcoxon** was not used: with heavy ties at zero and identical magnitudes the exact sign-flip test on the
   mean is the more faithful choice, and it is exact here by full enumeration.
"""
# ============================================================================= Holm and verdicts
fam = [r for r in ROWS if r["family"] and r.get("p") is not None]
adj = holm(np.array([r["p"] for r in fam]))
for r, a in zip(fam, adj):
    r["holm"] = float(a)
NFAM = len(fam)


def parse_rep(s):
    import re
    m = re.match(r"\s*([+-]?\d+(?:\.\d+)?)", s or "")
    return float(m.group(1)) if m else None


def verdict(r):
    if r["kind"] == "count":
        if r["reported"] in ("", "not reported"):
            return "new count (descriptive)"
        return "count reproduced" if str(r["repro"]).split(" of ")[0] in r["reported"] else "count differs"
    if r.get("p") is None:
        return "descriptive"
    infam = "holm" in r
    hp = r["holm"] if infam else r["p"]
    sig = hp < 0.05 and (r["lo"] is None or r["lo"] > 0 or r["hi"] < 0)
    if r.get("null_claim"):
        if r["lo"] is not None and -5 <= r["lo"] and r["hi"] <= 5:
            return "holds (no effect claimed; CI inside +/-5)"
        if sig and abs(r["est"]) >= 5:
            return "contradicted: effect found"
        return "no effect claimed; CI too wide to confirm"
    tag = "" if infam else " (unadjusted; not in Holm family)"
    if not sig:
        return ("does not survive Holm" if infam and r["p"] < 0.05 else "does not survive") + tag
    rep = parse_rep(r["reported"])
    smaller = rep is not None and abs(r["est"]) < 0.8 * abs(rep)
    wider = r["kind"] == "diff" and not math.isnan(r.get("plo", float("nan"))) and (r["hi"] - r["lo"]) > 1.25 * (r["phi"] - r["plo"])
    if smaller or wider:
        return "holds but " + " and ".join(x for x, y in (("smaller", smaller), ("wider", wider)) if y) + tag
    return "holds" + tag


def fmt_ci(r):
    if r["lo"] is None:
        return "-"
    if r["kind"] in ("diff", "pts", "share pts"):
        return f"[{r['lo']:+.1f}, {r['hi']:+.1f}]"
    if r["kind"] == "kappa":
        return f"[{r['lo']:.2f}, {r['hi']:.2f}]"
    return f"[{r['lo']:.0f}, {r['hi']:.0f}]%"


def fmt_est(r):
    if r["kind"] == "kappa":
        return f"{r['est']:.2f}"
    if r["kind"] in ("count", "share"):
        return f"{r['est']:.0f}%"
    return f"{r['est']:+.1f}"


def fp(x):
    return "-" if x is None else ("<0.0001" if x < 1e-4 else f"{x:.4f}")


def repro_ok(r):
    if r["kind"] != "diff":
        return "yes" if r["repro"] else "-"
    rep = parse_rep(r["reported"])
    m = parse_rep(r["repro"])
    if rep is None:
        return "n/a (cell values only)"
    tol = 1.0 if "cells" in r["reported"] else (0.06 if "." in r["reported"].split()[0] else 0.51)
    return "yes" if abs(m - rep) <= tol else f"NO ({m:+.1f})"


out = []
P = out.append
P("# R9 headline claims, re-analysed\n")
P("Generated by `reanalyze.py` (rerunnable; reads `R9-working/` through the study's own `summarize.load_runs`). "
  "Estimates are paired differences in points of attainment (0-100), per model tier, with the problem instance as the unit. "
  "Intervals are BCa bootstrap, 10,000 resamples. `perm p` is the exact two-sided paired sign-flip permutation p "
  "(full enumeration). `Holm p` adjusts across the family of "
  f"{NFAM} tests marked `F` (all per-tier, per-round effect tests; pooled-as-reported rows, per-level breakdowns, "
  "and claims of no effect are shown but kept out of the family). `reproduced` compares the stored data, run through the "
  "original script's own percentile bootstrap (`analyze.boot`, seed 20261202), with the figure in the report; the "
  "`original method` column shows what that bootstrap gives.\n")
P("Counts use Clopper-Pearson 95% intervals; `indep n` is the number of independent units (instances, accounts or chains), "
  "which is often smaller than the number of codings or texts quoted.\n")
P(SUMMARY)
for claim in dict.fromkeys(r["claim"] for r in ROWS):
    P(f"\n## {claim}\n")
    P("| Comparison | Tier | Round / measure | Reported | Original method on stored data | Reproduced | Estimate | Robust 95% CI | perm p | Holm p | Indep n | Units up/down | Prereg / post hoc | Verdict |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in [x for x in ROWS if x["claim"] == claim]:
        fl = " F" if r["family"] and r.get("p") is not None else ""
        P(f"| {r['label']}{' *' + r['note'] + '*' if r['note'] else ''} | {r['tier']} | {r['rnd']} | {r['reported']} | {r['repro']} | {repro_ok(r)} | "
          f"{fmt_est(r)} | {fmt_ci(r)} | {fp(r.get('p'))}{fl} | {fp(r.get('holm'))} | {r['n']} | {r.get('moved', '-')} | {r['prereg']} | {verdict(r)} |")
    tr = [t for t in TREND if t["claim"] == claim]
    if tr:
        P("\nDiscovery to replication (difference of round means; percentile two-sample bootstrap; 100,000-draw permutation p; not in the Holm family):\n")
        P("| Contrast | Tier | Later round minus R1 | 95% CI | perm p |")
        P("|---|---|---|---|---|")
        for t in tr:
            P(f"| {t['label']} | {t['tier']} | {t['obs']:+.1f} | [{t['lo']:+.1f}, {t['hi']:+.1f}] | {t['p']:.4f} |")
P(f"\nPooled-over-tiers figure for the scope review (claim 3) as the original computed it: {POOLED_H6[0]:+.1f} "
  f"[{POOLED_H6[1][0]:+.1f}, {POOLED_H6[1][1]:+.1f}] with n=32, though only 16 instances exist.\n")
P(NOTES)
(HERE / "results.md").write_text("\n".join(out))

# compact console summary
for r in ROWS:
    print(f"{r['claim'][:3]} {r['label'][:70]:70} {r['tier'][:8]:8} {r['rnd'][:22]:22} rep={r['reported'][:22]:22} repro={str(r['repro'])[:28]:28} "
          f"est={fmt_est(r):>7} ci={fmt_ci(r):18} p={fp(r.get('p')):>8} holm={fp(r.get('holm')):>8} n={r['n']:>3} -> {verdict(r)}")
for t in TREND:
    print("TREND", t["label"], t["tier"], f"{t['obs']:+.1f} [{t['lo']:+.1f},{t['hi']:+.1f}] p={t['p']:.4f}")
print("family size", NFAM, "kappa", KAPPA)
