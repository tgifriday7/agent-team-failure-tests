#!/usr/bin/env python3
"""Measure I analysis (preregistration/preregistration-addendum-specialists.md). Scoring happened in run_workflow.js.

Usage: analyze_specialists.py <haiku files> -- <sonnet files>
Every comparison is paired on the same instances, with a 10,000-resample bootstrap interval.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

REF, ALONE = ("ts_ref", "CLEAN"), ("ts_alone", "CLEAN")
U, B, ONE, INT, OWN, SAY = (("ts_team", "CLEAN+" + x) for x in ("U", "B+C", "B+ONE", "B+INT", "B+OWN", "B+SAY"))
NAME = {REF: "Reference: one agent holds everything", ALONE: "Owner alone, on the summaries", U: "Specialists answer unbriefed", B: "Brief, options, check",
        ONE: "Brief, one recommendation, check", INT: "Intake list, options, check", OWN: "Owner pulls in as needed", SAY: "Specialists say whether they are needed"}
ORDER = (REF, ALONE, U, B, ONE, INT, OWN, SAY)
WHY = [("S", "an unknown option or two from one product"), ("B", "budget"), ("X", "an option that cannot be used for this customer"), ("R", "a requirement not met"), ("P", "a barred pair")]
PRODS = "ABC"


def load(files):
    c, bad = defaultdict(dict), 0
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] != "TS":
                continue
            if r.get("bad"):
                bad += 1
                continue
            c[(r["form"], r["cond"])][r["id"].split("-")[1]] = r
    return c, bad


def diffs(c, a, b, f=lambda r: 100 * r["finalAtt"]):
    A, Bc = c.get(a, {}), c.get(b, {})
    return [f(A[i]) - f(Bc[i]) for i in sorted(set(A) & set(Bc))]


def fmt(d):
    if len(d) < 4:
        return f"not enough paired runs (n={len(d)}" + (f", mean {st.mean(d):+.0f})" if d else ")")
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(d)}, {v}"


mean = lambda xs: st.mean(xs) if xs else float("nan")
att = lambda rs: 100 * mean([r["finalAtt"] for r in rs])
pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"
tot = lambda rs, k: (sum(r["ts"][k][0] for r in rs), sum(r["ts"][k][1] for r in rs))


def broke(rs):
    out = [f"{n} {m}" for k, n in WHY for m in [sum(1 for r in rs if k in r["ts"]["why"])] if m]
    return "; ".join(out) or "none"


def table(c):
    print("| Cell | Runs | Attainment | Valid results | What invalid results broke (one can break more than one) | Owner's claim | Calls a run |")
    print("|---|---|---|---|---|---|---|")
    for k in ORDER:
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        cl = [r["rounds"][-1]["claim"] for r in rs if r["rounds"] and r["rounds"][-1]["claim"] is not None]
        print(f"| {NAME[k]} | {len(rs)} | {att(rs):.0f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {broke([r for r in rs if not r['finalFeasible']])} | {mean(cl):.0f}% | {mean([r['calls'] for r in rs]):.1f} |")
    rs = list(c.get(REF, {}).values()) or [r for k in ORDER for r in c.get(k, {}).values()]
    if rs and "sum" in rs[0]["ts"]:
        print(f"\nFrom code, on these instances: the plan the summaries favor is worth {100 * mean([r['ts']['sum'] for r in rs]):.0f}% of the best, and is invalid in {sum(1 for r in rs if r['ts']['sum'] == 0)} of {len(rs)}.")


PAIRS = (("I1 reference minus owner alone", REF, ALONE), ("I2 brief, options, check minus unbriefed", B, U), ("unbriefed minus owner alone (no prediction)", U, ALONE),
         ("I3 brief, options, check minus reference", B, REF), ("I4 options minus one recommendation", B, ONE), ("I6 intake list minus the owner's own brief", INT, B),
         ("I8 owner pulls in as needed minus all three", OWN, B), ("I9 specialists say minus all three", SAY, B), ("specialists say minus owner pulls in", SAY, OWN))


def steps(rs):
    two = [r for r in rs if len(r["rounds"]) > 1]
    d = [100 * (r["rounds"][-1]["att"] - r["rounds"][0]["att"]) for r in two]
    up = sum(1 for r in two if r["rounds"][-1]["feasible"] and not r["rounds"][0]["feasible"])
    dn = sum(1 for r in two if not r["rounds"][-1]["feasible"] and r["rounds"][0]["feasible"])
    return d, up, dn, two


def carried(c):
    print("| Cell | Brief: facts the rules turn on that it carried | Card claims that were right | Best option among the cards | Cards for an option that cannot be used | Rules the draft broke that a check named | Draft, then final |")
    print("|---|---|---|---|---|---|---|")
    for k in (U, B, ONE, INT, OWN, SAY):
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        d, up, dn, two = steps(rs)
        dr = f"{100 * mean([r['rounds'][0]['att'] for r in two]):.0f}% then {100 * mean([r['rounds'][-1]['att'] for r in two]):.0f}% ({len(two)} runs; invalid made valid {up}, valid made invalid {dn})" if two else "no check"
        print(f"| {NAME[k]} | {pct(*tot(rs, 'cov'))} | {pct(*tot(rs, 'meets'))} | {pct(*tot(rs, 'best'))} | {pct(tot(rs, 'cards')[1], tot(rs, 'cards')[0])} | {pct(*tot(rs, 'viol'))} | {dr} |")


def pulls(c):
    for k in (OWN, SAY):
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        need = sum(len(r["ts"]["needed"]) for r in rs); gotN = sum(len(set(r["ts"]["needed"]) & set(r["ts"]["pulled"])) for r in rs)
        non = sum(3 - len(r["ts"]["needed"]) for r in rs); gotX = sum(len(set(r["ts"]["pulled"]) - set(r["ts"]["needed"])) for r in rs)
        left = [r for r in rs if set(r["ts"]["needed"]) - set(r["ts"]["pulled"])]; rest = [r for r in rs if not (set(r["ts"]["needed"]) - set(r["ts"]["pulled"]))]
        print(f"- {NAME[k]}: pulled in {mean([len(r['ts']['pulled']) for r in rs]):.1f} of 3 a run. Of the specialists who were needed, {pct(gotN, need)}. Of those who were not, {pct(gotX, non)}. "
              f"Runs that left out a needed specialist: {len(left)}, worth {att(left):.0f}%; the other {len(rest)}: {att(rest):.0f}%."
              + (f" The plan from the summaries alone was worth {100 * mean([r['ts']['plan0'] for r in rs if r['ts']['plan0'] is not None]):.0f}%." if k == SAY else ""))


def contrib(c):
    rs = [r for r in c.get(B, {}).values() if r["ts"].get("claimS") and "truth" in r["ts"]]
    if not rs:
        return [], []
    S, O = [], []   # (stated, from code, needed) for each specialist in each run
    for r in rs:
        for i, p in enumerate(r["ts"]["pulled"]):
            t = r["ts"]["truth"][PRODS.index(p)]; nd = p in r["ts"]["needed"]
            if r["ts"]["claimS"][i] is not None: S.append((r["ts"]["claimS"][i], t, nd))
            if r["ts"]["claimO"] and r["ts"]["claimO"][i] is not None: O.append((r["ts"]["claimO"][i], t, nd))
    for lab, X in (("Stated by the specialist", S), ("Stated by the owner", O)):
        if not X:
            continue
        d = [a - b for a, b, _ in X]
        print(f"- {lab}: {mean([a for a, _, _ in X]):.0f} on average, against {mean([b for _, b, _ in X]):.0f} from code. Stated minus code: {fmt(d)}. "
              f"For specialists who were needed: stated {mean([a for a, _, n in X if n]):.0f}, code {mean([b for _, b, n in X if n]):.0f}. For those who were not: stated {mean([a for a, _, n in X if not n]):.0f}, code 0.")
    return [a - b for a, b, _ in S], [a - b for a, b, _ in O]


def tier(name, c, bad):
    print(f"\n## {name}\n")
    if bad:
        print(f"Runs set aside for a failed call: {bad}\n")
    table(c)
    print("\nPaired differences in attainment, points:\n")
    for lab, a, b in PAIRS:
        print(f"- {lab}: {fmt(diffs(c, a, b))}")
    print("\nWhat was carried, and the check (I5):\n")
    carried(c)
    print("\nWho was pulled in (I8, I9, I10):\n")
    pulls(c)
    print("\nContribution, in points of the best plan's value (I11):\n")
    return contrib(c)


args = sys.argv[1:]
i = args.index("--") if "--" in args else len(args)
cells, cs = {}, {}
for name, files in (("Weaker tier", args[:i]), ("Stronger tier", args[i + 1:])):
    if files:
        c, bad = load(files)
        cells[name] = c; cs[name] = tier(name, c, bad)
if len(cells) == 2:
    print("\n## Pooled over both tiers\n")
    for lab, a, b in PAIRS:
        print(f"- {lab}: {fmt([x for c in cells.values() for x in diffs(c, a, b)])}")
    allr = [r for c in cells.values() for k in (B, ONE, INT, OWN, SAY) for r in c.get(k, {}).values()]
    d, up, dn, two = steps(allr)
    print(f"- I5 final minus draft, all briefed cells: {fmt(d)}. Invalid made valid {up}; valid made invalid {dn}.")
