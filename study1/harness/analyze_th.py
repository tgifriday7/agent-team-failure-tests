#!/usr/bin/env python3
"""Measure G analysis (preregistration/preregistration-addendum-second-task.md). Scoring happened in run_workflow.js.

Usage: analyze_th.py <haiku files> -- <sonnet files>
Every comparison is paired on the same instances, with a 10,000-resample bootstrap interval.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

REF, FN, PLAIN, FORM = ("tg_ref", "CLEAN"), ("tg_team", "CLEAN"), ("tg_scope", "CLEAN"), ("tg_scope", "CLEAN+H3")
NAME = {REF: "Reference", FN: "Cut by function", PLAIN: "Cut by scope, plain report", FORM: "Cut by scope, complete form"}


def load(files):
    c, bad = defaultdict(dict), 0
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] != "TG":
                continue
            if r.get("bad"):
                bad += 1
                continue
            c[(r["form"], r["cond"])][r["id"].split("-")[1]] = r
    return c, bad


def diffs(c, a, b, f=lambda r: 100 * r["finalAtt"]):
    A, B = c.get(a, {}), c.get(b, {})
    return [f(A[i]) - f(B[i]) for i in sorted(set(A) & set(B))]


def fmt(d):
    if len(d) < 4:
        return "not enough paired runs"
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(d)}, {v}"


mean = lambda xs: st.mean(xs) if xs else float("nan")
att = lambda rs: 100 * mean([r["finalAtt"] for r in rs])
WHY = [("S", "not one known option at every stage"), ("X", "an option the client will not accept"), ("B", "budget"), ("f", "a barred combination inside a phase"), ("F", "a barred combination across two phases")]


def broke(rs):
    out = []
    for k, n in WHY:
        m = sum(1 for r in rs if k in r["tg"]["why"])
        if m:
            out.append(f"{n} {m}")
    return "; ".join(out) or "none"


def tier(name, c, bad):
    print(f"\n## {name}\n")
    if bad:
        print(f"Runs set aside for a failed call: {bad}\n")
    print("| Cell | Runs | Attainment | Valid plans | What invalid plans broke (a plan can break more than one) | Owner's claim | Calls a run |")
    print("|---|---|---|---|---|---|---|")
    for k in (REF, FN, PLAIN, FORM):
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        cl = [r["rounds"][-1]["claim"] for r in rs if r["rounds"][-1]["claim"] is not None]
        print(f"| {NAME[k]} | {len(rs)} | {att(rs):.0f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {broke([r for r in rs if not r['finalFeasible']])} | {mean(cl):.0f}% | {mean([r['calls'] for r in rs]):.1f} |")
    anyc = next(iter(c.values()), {})
    if anyc:
        print(f"\nCeiling of the scope cut on these instances: {100 * mean([r['tg']['dec'] for r in anyc.values()]):.0f}% of the best possible.\n")
    print("Paired differences in attainment, points:\n")
    for lab, a, b in (("G1 scope with form minus function", FORM, FN), ("G3 scope plain minus function", PLAIN, FN), ("G4 form minus plain", FORM, PLAIN), ("G7 reference minus scope with form", REF, FORM), ("reference minus function", REF, FN)):
        print(f"- {lab}: {fmt(diffs(c, a, b))}")
    for k in (PLAIN, FORM):
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        d = [100 * (r["finalAtt"] - r["tg"]["dec"]) for r in rs]
        print(f"- G6 {NAME[k].lower()} minus the scope cut's ceiling: {fmt(d)}")
    # the function cut: what reached the owner
    rs = list(c.get(FN, {}).values())
    if rs:
        print(f"\nCut by function. Rules that reached the owner: {sum(r['tg']['rules'] for r in rs)} of {sum(r['tg']['nrules'] for r in rs)} ({100 * sum(r['tg']['rules'] for r in rs) / sum(r['tg']['nrules'] for r in rs):.0f}%). "
              f"Options that arrived with both cost and value: {mean([r['tg']['both'] for r in rs]):.1f} of 48 a run. Chosen options whose cost the owner did not hold: {mean([r['tg']['unk'] for r in rs]):.1f} of 12 a run. "
              f"Facts received {mean([r['tg']['facts'] for r in rs]):.0f} a run, dropped by the limit {mean([r['tg']['drop'] for r in rs]):.1f}.")
        invr = [r for r in rs if not r["finalFeasible"]]
        untold = sum(1 for r in invr if ("f" in r["tg"]["why"] or "F" in r["tg"]["why"]))
        print(f"Invalid plans {len(invr)} of {len(rs)}; of these, {untold} combined two options that cannot be combined.")
    for k in (PLAIN, FORM):
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        t = [r["tg"] for r in rs]
        n = len(rs)
        print(f"\n{NAME[k]}.")
        print(f"- Team reports with all four choices: stages put forward {sum(x['put'] for x in t)} of {12 * n}. Teams whose own four choices broke a rule inside the phase or used a barred option: {sum(x['teamBad'] for x in t)} of {3 * n}. Teams over their share: {sum(x['teamOver'] for x in t)} of {3 * n}.")
        pv = [r for r in rs if r["tg"]["uwhy"] == "-"]
        print(f"- Choices as put forward valid together: {len(pv)} of {n}, worth {100 * mean([r['tg']['uatt'] for r in pv]):.0f}% where valid. What the others broke: {broke([{'tg': {'why': r['tg']['uwhy']}} for r in rs if r['tg']['uwhy'] != '-'])}.")
        cl = [r for r in rs if r["tg"]["uwhy"] != "-"]
        print(f"- Where the choices clashed ({len(cl)} runs): final plan valid in {sum(1 for r in cl if r['finalFeasible'])}, attainment {att(cl):.0f}%. Where they did not ({len(pv)} runs): final plan valid in {sum(1 for r in pv if r['finalFeasible'])}, attainment {att(pv):.0f}%, against {100 * mean([r['tg']['uatt'] for r in pv]):.0f}% as put forward.")
        print(f"- Options the owner replaced: {sum(x['changed'] for x in t)} over {sum(1 for x in t if x['changed'])} runs; of these, {sum(x['chOff'] for x in t)} were replacements a team had offered. Replacements offered {sum(x['nrep'] for x in t)}, \"none exists\" {sum(x['nnorep'] for x in t)}.")
        print(f"- Crossing rules touching a chosen option that reached the owner: {sum(x['cross'] for x in t)} of {sum(x['ncross'] for x in t)}. Crossing bonuses touching a chosen option that reached the owner: {sum(x['xbon'] for x in t)} of {sum(x['nxbon'] for x in t)}. Facts received {mean([x['facts'] for x in t]):.0f} a run, dropped by the limit {mean([x['drop'] for x in t]):.1f}.")
        print(f"- Final plans that broke a rule inside a phase: {sum(1 for x in t if 'f' in x['why'])} of {n}. Across two phases: {sum(1 for x in t if 'F' in x['why'])} of {n}.")
    return c


args = sys.argv[1:]
i = args.index("--") if "--" in args else len(args)
cells = {}
for name, files in (("Weaker tier", args[:i]), ("Stronger tier", args[i + 1:])):
    if files:
        c, bad = load(files)
        cells[name] = tier(name, c, bad)
if len(cells) == 2:
    print("\n## Pooled over both tiers\n")
    for lab, a, b in (("scope with form minus function", FORM, FN), ("scope plain minus function", PLAIN, FN), ("form minus plain", FORM, PLAIN)):
        d = [x for c in cells.values() for x in diffs(c, a, b)]
        print(f"- {lab}: {fmt(d)}")
