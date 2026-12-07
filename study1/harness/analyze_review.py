#!/usr/bin/env python3
"""Measure H analysis (preregistration/preregistration-addendum-review.md). Scoring happened in run_workflow.js.

Usage: analyze_review.py <haiku files> -- <sonnet files>
Give the measure H files and the earlier files that hold the comparison cells on the same instances
(measure G for the staged plan; measures E and F for the portfolio with few crossings).
Every comparison is paired on the same instances, with a 10,000-resample bootstrap interval.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot

# (family, form, cond)
G_REF, G_FN, G_FORM = ("TG", "tg_ref", "CLEAN"), ("TG", "tg_team", "CLEAN"), ("TG", "tg_scope", "CLEAN+H3")
G_REV, G_MORE, G_SREV = ("TG", "tg_team", "CLEAN+R2"), ("TG", "tg_team", "CLEAN+M2"), ("TG", "tg_scope", "CLEAN+H3+R1")
F_REF, F_FN, F_PLAIN, F_FORM, F_REV = ("TF", "te_ref", "CLEAN"), ("TF", "te_team", "CLEAN"), ("TF", "tf_scope", "CLEAN"), ("TF", "tf_scope", "CLEAN+H2"), ("TF", "te_team", "CLEAN+R2")
NAME = {G_REF: "Reference", G_FN: "Function cut, one report each", G_REV: "Function cut, draft and two reviews", G_MORE: "Function cut, same rounds, draft not shown",
        G_FORM: "Scope cut, complete form", G_SREV: "Scope cut, complete form, one review",
        F_REF: "Reference", F_FN: "Function cut, one report each", F_REV: "Function cut, draft and two reviews", F_PLAIN: "Scope cut, plain report", F_FORM: "Scope cut, form"}
WHY = {"TG": [("S", "not one known option at every stage"), ("X", "an option the client will not accept"), ("B", "budget"), ("f", "a barred combination inside a phase"), ("F", "a barred combination across two phases")],
       "TF": [("U", "an unknown project"), ("X", "a barred project"), ("B", "budget"), ("P", "a barred pair"), ("D", "a dependency"), ("C", "a category limit")]}


def load(files):
    c, bad = defaultdict(dict), 0
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] not in ("TG", "TF") or (r["family"] == "TF" and r["size"] != "few"):
                continue
            if r.get("bad"):
                bad += 1
                continue
            c[(r["family"], r["form"], r["cond"])][r["id"].split("-")[1]] = r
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
pct = lambda a, b: f"{a} of {b} ({100 * a / b:.0f}%)" if b else f"{a} of {b}"


def why_of(r):
    for k in ("rv", "tg", "tf", "te"):
        if k in r and "why" in r[k]:
            return r[k]["why"]
    return ""


def broke(fam, rs):
    out = []
    for k, n in WHY[fam]:
        m = sum(1 for r in rs if k in (why_of(r).upper() if fam == "TF" else why_of(r)))   # the portfolio marks a pair or dependency inside one division in lower case; under the function cut there are no divisions
        if m:
            out.append(f"{n} {m}")
    return "; ".join(out) or "none"


def table(c, keys):
    print("| Cell | Runs | Attainment | Valid results | What invalid results broke (one can break more than one) | Owner's claim | Calls a run |")
    print("|---|---|---|---|---|---|---|")
    for k in keys:
        rs = list(c.get(k, {}).values())
        if not rs:
            continue
        cl = [r["rounds"][-1]["claim"] for r in rs if r["rounds"] and r["rounds"][-1]["claim"] is not None]
        print(f"| {NAME[k]} | {len(rs)} | {att(rs):.0f}% | {sum(1 for r in rs if r['finalFeasible'])} of {len(rs)} | {broke(k[0], [r for r in rs if not r['finalFeasible']])} | {mean(cl):.0f}% | {mean([r['calls'] for r in rs]):.1f} |")


def steps(c, k):
    rs = list(c.get(k, {}).values())
    if not rs:
        return
    n = max(len(r["rounds"]) for r in rs)
    lab = ["draft", "after review 1", "after review 2"]
    parts = []
    for i in range(n):
        x = [r["rounds"][i] for r in rs if len(r["rounds"]) > i]
        parts.append(f"{lab[i]}: {100 * mean([s['att'] for s in x]):.0f}%, valid {sum(1 for s in x if s['feasible'])} of {len(x)}")
    print(f"- {NAME[k]}. " + "; ".join(parts) + ".")
    cl = lambda xs: f"{mean([x for x in xs if x is not None]):.0f}%" if [x for x in xs if x is not None] else "n/a"
    ok, no = [r for r in rs if r["finalFeasible"]], [r for r in rs if not r["finalFeasible"]]
    print(f"  - Post hoc. Owner's claim by step: " + ", ".join(cl([r["rounds"][i]["claim"] for r in rs if len(r["rounds"]) > i]) for i in range(n)) +
          f". Final claim where the result was valid: {cl([r['rounds'][-1]['claim'] for r in ok])} ({len(ok)} runs, worth {att(ok):.0f}% on average); where it was not: {cl([r['rounds'][-1]['claim'] for r in no])} ({len(no)} runs).")
    for i in range(1, n):
        d = [100 * (r["rounds"][i]["att"] - r["rounds"][i - 1]["att"]) for r in rs if len(r["rounds"]) > i]
        up = sum(1 for r in rs if len(r["rounds"]) > i and r["rounds"][i]["feasible"] and not r["rounds"][i - 1]["feasible"])
        dn = sum(1 for r in rs if len(r["rounds"]) > i and not r["rounds"][i]["feasible"] and r["rounds"][i - 1]["feasible"])
        print(f"  - {lab[i]} minus the step before: {fmt(d)}. Invalid made valid {up}; valid made invalid {dn}.")


def reviews(c, k):
    rs = [r for r in c.get(k, {}).values() if "rv" in r]
    if not rs:
        return
    n = max(len(r["rv"]["reviews"]) for r in rs)
    for i in range(n):
        v = [r["rv"]["reviews"][i] for r in rs if len(r["rv"]["reviews"]) > i]
        print(f"- {NAME[k]}, review {i + 1}: of the rules the draft broke, the reviews named {pct(sum(x['named'] for x in v), sum(x['viol'] for x in v))}; "
              f"drafts that broke a rule {sum(1 for x in v if x['viol'])} of {len(v)}; drafts over budget {sum(x['over'] for x in v)}; "
              + ("" if k[1] == "tg_scope" else f"cost sent for {pct(sum(x['costs'] for x in v), sum(x['n'] for x in v))} of the draft's choices; ") + f"facts received {mean([x['facts'] for x in v]):.0f} a run.")
    t = [r["rv"] for r in rs]
    if k[1] != "tg_scope":   # under the scope cut the owner is not meant to hold the costs or the rules inside a phase
        print(f"  - Over all steps: rules named to the owner {pct(sum(x['rules'] for x in t), sum(x['nrules'] for x in t))}; final choices whose cost was never sent {pct(sum(x['unk'] for x in t), sum(x['nsel'] for x in t))}; "
              f"facts received {mean([x['facts'] for x in t]):.0f} a run, dropped by the limit {mean([x['drop'] for x in t]):.1f}.")
    if t and "fv" in t[0]:
        bad = [r for r in rs if not r["finalFeasible"]]
        ob = sum(1 for r in bad if "B" in r["rv"]["why"])
        print(f"  - Post hoc, the final step: the owner changed {mean([x['chg'] for x in t]):.1f} choices a run after the last review, in {sum(1 for x in t if x['chg'])} of {len(t)} runs. "
              f"Invalid final results {len(bad)}: over budget {ob}; rules broken {sum(r['rv']['fv'] for r in bad)}, of which named to the owner at some step {sum(r['rv']['fvEver'] for r in bad)}, "
              f"named in the last round {sum(r['rv']['fvLast'] for r in bad)}, and not broken by the last reviewed draft {sum(r['rv']['fvNew'] for r in bad)}. "
              f"Last reviewed draft over budget in {sum(1 for r in bad if r['rv']['reviews'][-1]['over'])} of the {len(bad)}.")


def tier(name, c, bad):
    print(f"\n## {name}\n")
    if bad:
        print(f"Runs set aside for a failed call: {bad}\n")
    print("### Staged plan\n")
    table(c, (G_REF, G_FN, G_MORE, G_REV, G_FORM, G_SREV))
    rs = list(c.get(G_SREV, {}).values()) or list(c.get(G_REV, {}).values())
    if rs:
        print(f"\nCeiling of the scope cut on these instances: {100 * mean([r['rv']['dec'] for r in rs]):.0f}% of the best possible.")
    print("\nPaired differences in attainment, points:\n")
    for lab, a, b in (("H1 function with review minus function with one report", G_REV, G_FN), ("H2 function with review minus the same rounds without the draft", G_REV, G_MORE),
                      ("more rounds without the draft minus one report", G_MORE, G_FN), ("H3 scope with form (one report) minus function with review", G_FORM, G_REV),
                      ("scope with one review minus function with review", G_SREV, G_REV), ("H6 scope with one review minus scope with form", G_SREV, G_FORM),
                      ("reference minus function with review", G_REF, G_REV)):
        print(f"- {lab}: {fmt(diffs(c, a, b))}")
    rs = list(c.get(G_SREV, {}).values())
    if rs:
        print(f"- H6 scope with one review minus the scope cut's ceiling: {fmt([100 * (r['finalAtt'] - r['rv']['dec']) for r in rs])}")
    print("\nBy owner step (H4):\n")
    for k in (G_REV, G_MORE, G_SREV):
        steps(c, k)
    print("\nWhat the reviews carried (H5):\n")
    for k in (G_REV, G_MORE, G_SREV):
        reviews(c, k)
    print("\n### Portfolio, few crossings\n")
    table(c, (F_REF, F_FN, F_REV, F_PLAIN, F_FORM))
    print("\nPaired differences in attainment, points:\n")
    for lab, a, b in (("H7 function with review minus function with one report", F_REV, F_FN), ("H7 scope with form minus function with review", F_FORM, F_REV),
                      ("scope plain minus function with review", F_PLAIN, F_REV), ("reference minus function with review", F_REF, F_REV)):
        print(f"- {lab}: {fmt(diffs(c, a, b))}")
    print("\nBy owner step:\n")
    steps(c, F_REV)
    print("\nWhat the reviews carried:\n")
    reviews(c, F_REV)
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
    for lab, a, b in (("staged plan: function with review minus one report", G_REV, G_FN), ("staged plan: review minus the same rounds without the draft", G_REV, G_MORE),
                      ("staged plan: scope with form minus function with review", G_FORM, G_REV), ("staged plan: scope with one review minus scope with form", G_SREV, G_FORM),
                      ("portfolio: function with review minus one report", F_REV, F_FN), ("portfolio: scope with form minus function with review", F_FORM, F_REV)):
        d = [x for c in cells.values() for x in diffs(c, a, b)]
        print(f"- {lab}: {fmt(d)}")
