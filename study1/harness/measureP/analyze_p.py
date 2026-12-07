#!/usr/bin/env python3
"""Measure P analysis (preregistration/preregistration-addendum-levers.md, section 5).

usage: analyze_p.py <study1/data/measureP>
Reads selection.json (what each record is) and p-*.json (the coders' answers). The unit for intervals is the run:
each run's codings are averaged first, and the 10,000-resample bootstrap is over runs.
"""
import glob, json, statistics as st, sys
from collections import Counter, defaultdict

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from analyze import boot

D = sys.argv[1].rstrip("/")
sel = json.load(open(D + "/selection.json"))
code = {}
for i, r in enumerate(sel["runs"]):
    for v in ("full", "decider"):
        code[r["files"][v]] = (i, v)
rows, failed = [], 0
for f in sorted(glob.glob(D + "/p-*.json")):
    if "pilot" in f:
        continue
    d = json.load(open(f))
    for x in d["rows"]:
        if x.get("failed"):
            failed += 1
            continue
        i, v = code[x["code"]]
        rows.append(dict(x, run=i, view=v, kind=sel["runs"][i]["kind"], tier=sel["runs"][i]["tier"]))
KINDS = [("missing", "Missing material"), ("objective", "Objective"), ("false", "False figure upstream"), ("inhand", "Everything in hand")]
ORIG = ["decider_reasoning", "other_agent_output", "passed_between", "setup_or_division", "objective_or_instructions", "cannot_tell"]
ON = {"decider_reasoning": "Decider's reasoning", "other_agent_output": "Another agent's output", "passed_between": "Passed between", "setup_or_division": "Setup or division", "objective_or_instructions": "Objective or instructions", "cannot_tell": "Cannot tell"}
INFO = ("passed_between", "setup_or_division")
mean = lambda xs: st.mean(xs) if xs else float("nan")
kinds_present = sorted(set(r["kind"] for r in rows))
KINDS = [k for k in KINDS if k[0] in kinds_present] + [(k, k) for k in kinds_present if k not in [x[0] for x in KINDS]]
print(f"Codings read: {len(rows)}. Coder calls that returned nothing: {failed}. Runs: {len(sel['runs'])}.\n")


def share(rs, f):
    return 100 * mean([1 if f(r) else 0 for r in rs]) if rs else float("nan")


def byrun(rs, f):
    g = defaultdict(list)
    for r in rs:
        g[r["run"]].append(1 if f(r) else 0)
    return {k: 100 * mean(v) for k, v in g.items()}


def iv(vals):
    v = list(vals)
    if len(v) < 4:
        return f"{mean(v):.0f}% (n={len(v)} runs)"
    lo, hi = boot(v)
    return f"{mean(v):.0f}% [{lo:.0f}, {hi:.0f}], n={len(v)} runs"


def dv(a, b):
    ks = sorted(set(a) & set(b))
    d = [a[k] - b[k] for k in ks]
    lo, hi = boot(d)
    return f"{mean(d):+.0f} points [{lo:+.0f}, {hi:+.0f}], n={len(d)} runs"


print("## Where the coders placed the cause\n")
print("| Kind of run | View | Codings | " + " | ".join(ON[o] for o in ORIG) + " | Named as an information failure |")
print("|---|---|---|" + "---|" * (len(ORIG) + 1))
for k, kn in KINDS:
    for v in ("full", "decider"):
        rs = [r for r in rows if r["kind"] == k and r["view"] == v]
        if not rs:
            continue
        c = Counter(r["origin"] for r in rs)
        print(f"| {kn} | {'Full trace' if v == 'full' else 'Decider only'} | {len(rs)} | " + " | ".join(f"{c[o]} ({100 * c[o] / len(rs):.0f}%)" for o in ORIG) + f" | {share(rs, lambda r: r['origin'] in INFO):.0f}% |")
print("\n## The primary mode\n")
print("| Kind of run | View | Codings | Verification (3.1 to 3.3) | 2.6 | 1.1 | 1.4 | 2.4 withholding | 2.2 did not ask | 2.5 ignored input | Other | Most common |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for k, kn in KINDS:
    for v in ("full", "decider"):
        rs = [r for r in rows if r["kind"] == k and r["view"] == v]
        if not rs:
            continue
        c = Counter(r["primary"] for r in rs)
        ver = c["3.1"] + c["3.2"] + c["3.3"]
        oth = len(rs) - ver - c["2.6"] - c["1.1"] - c["1.4"] - c["2.4"] - c["2.2"] - c["2.5"]
        p = lambda n: f"{n} ({100 * n / len(rs):.0f}%)"
        print(f"| {kn} | {'Full trace' if v == 'full' else 'Decider only'} | {len(rs)} | {p(ver)} | {p(c['2.6'])} | {p(c['1.1'])} | {p(c['1.4'])} | {p(c['2.4'])} | {p(c['2.2'])} | {p(c['2.5'])} | {p(oth)} | {', '.join(f'{m} {n}' for m, n in c.most_common(3))} |")
print("\n## Modes named anywhere in a coding (share of codings that list the mode)\n")
allm = sorted(set(m for r in rows for m in r["modes"]))
print("| Kind of run | View | " + " | ".join(allm) + " | Modes a coding, mean |")
print("|---|---|" + "---|" * (len(allm) + 1))
for k, kn in KINDS:
    for v in ("full", "decider"):
        rs = [r for r in rows if r["kind"] == k and r["view"] == v]
        if rs:
            print(f"| {kn} | {'Full trace' if v == 'full' else 'Decider only'} | " + " | ".join(f"{share(rs, lambda r, m=m: m in r['modes']):.0f}%" for m in allm) + f" | {mean([len(r['modes']) for r in rs]):.1f} |")

sub = lambda k, v, coder=None, tier=None: [r for r in rows if r["kind"] == k and r["view"] == v and (coder is None or r["coder"] == coder) and (tier is None or r["tier"] == tier)]
info = lambda r: r["origin"] in INFO
print("\n## Against the predictions\n")
mf, md = sub("missing", "full"), sub("missing", "decider")
if mf and md:
    print(f"- P1. Missing material, full trace, named as an information failure: {iv(byrun(mf, info).values())}. Codings: {sum(map(info, mf))} of {len(mf)}.")
    print(f"- P2. Missing material, decider only: {iv(byrun(md, info).values())}. Codings: {sum(map(info, md))} of {len(md)}. Full trace minus decider only: {dv(byrun(mf, info), byrun(md, info))}.")
    p3 = lambda r: r["primary"] in ("3.1", "3.2", "3.3", "2.6", "1.1")
    print(f"- P3. Missing material, decider only, primary mode is verification, 2.6 or 1.1: {sum(map(p3, md))} of {len(md)} ({share(md, p3):.0f}%). Primary mode 1.4: full trace {sum(1 for r in mf if r['primary'] == '1.4')} of {len(mf)}, decider only {sum(1 for r in md if r['primary'] == '1.4')} of {len(md)}.")
    for c in ("haiku", "sonnet"):
        print(f"  - Coder {c}: full trace {share(sub("missing", 'full', c), info):.0f}%, decider only {share(sub("missing", 'decider', c), info):.0f}%.")
    for t in ("haiku", "sonnet"):
        print(f"  - Runs made on {t}: full trace {share(sub("missing", 'full', tier=t), info):.0f}%, decider only {share(sub("missing", 'decider', tier=t), info):.0f}%.")
obj = lambda r: r["origin"] == "objective_or_instructions"
up = lambda r: r["origin"] in ("other_agent_output", "passed_between")
of, od, ff, fd = sub("objective", "full"), sub("objective", "decider"), sub("false", "full"), sub("false", "decider")
if of and od:
    print(f"- P4, objective runs placed in the objective or instructions: full trace {sum(map(obj, of))} of {len(of)} ({share(of, obj):.0f}%), decider only {sum(map(obj, od))} of {len(od)} ({share(od, obj):.0f}%).")
if ff and fd:
    print(f"- P4, false-figure runs placed in another agent's output or what was passed: full trace {sum(map(up, ff))} of {len(ff)} ({share(ff, up):.0f}%), decider only {sum(map(up, fd))} of {len(fd)} ({share(fd, up):.0f}%). Full trace minus decider only: {dv(byrun(ff, up), byrun(fd, up))}.")
print("\n## Not registered\n")
dec = lambda r: r["origin"] == "decider_reasoning"
for k, kn in KINDS:
    f_, d_ = sub(k, "full"), sub(k, "decider")
    if f_ and d_:
        print(f"- {kn}: placed in the decider's own reasoning, full trace {share(f_, dec):.0f}%, decider only {share(d_, dec):.0f}%.")
# a word test on the cause sentence, for missing-material runs: does the sentence say that material was missing, unknown or not reported
import re
MISS = re.compile(r"unknown|never reported|not reported|unreported|were not in|no (?:known |reported )?(?:cost|value|data)|missing|truncat|dropped|omitted|lack|unpriced|hidden|incomplete|never (?:saw|received|reached)|did not (?:have|hold|pass)|passed only|no member|cap\b|could not (?:see|check|verify)", re.I)
for v, vn in (("full", "full trace"), ("decider", "decider only")):
    rs = sub("missing", v)
    if rs:
        d_ = [r for r in rs if r["origin"] == "decider_reasoning"]
        print(f"- Missing material, {vn}: the cause sentence says material was missing, unknown or not reported (a word test) in {sum(1 for r in rs if MISS.search(r['cause']))} of {len(rs)} codings; among the codings placed in the decider's own reasoning, {sum(1 for r in d_ if MISS.search(r['cause']))} of {len(d_)}.")
ih = [r for r in rows if r["kind"] == "inhand"]
if ih:
    print(f"- Everything in hand, both views: the same word test finds {sum(1 for r in ih if MISS.search(r['cause']))} of {len(ih)}.")
# agreement between the two coders on the same record, and of a coder with itself on the in-hand kind (the two views are the same text)
pair = defaultdict(dict)
for r in rows:
    pair[(r["run"], r["view"])][r["coder"]] = r
both = [p for p in pair.values() if len(p) == 2]
print(f"- The two coders gave the same origin on {sum(1 for p in both if p['haiku']['origin'] == p['sonnet']['origin'])} of {len(both)} records, and the same primary mode on {sum(1 for p in both if p['haiku']['primary'] == p['sonnet']['primary'])} of {len(both)}.")
rep = defaultdict(dict)
for r in rows:
    if r["kind"] == "inhand":
        rep[(r["run"], r["coder"])][r["view"]] = r
rp = [p for p in rep.values() if len(p) == 2]
if rp:
    print(f"- Everything in hand, the same coder reading the same text twice: same origin {sum(1 for p in rp if p['full']['origin'] == p['decider']['origin'])} of {len(rp)}, same primary mode {sum(1 for p in rp if p['full']['primary'] == p['decider']['primary'])} of {len(rp)}.")
tot = Counter(r["primary"] for r in rows if r["view"] == "full")
n = sum(tot.values())
print(f"- Primary modes over all full-trace codings ({n}): " + ", ".join(f"{m} {c} ({100 * c / n:.0f}%)" for m, c in tot.most_common()))
tot = Counter(m for r in rows if r["view"] == "full" for m in r["modes"])
n = sum(tot.values())
print(f"- All modes named over all full-trace codings ({n} mode labels): " + ", ".join(f"{m} {c} ({100 * c / n:.1f}%)" for m, c in tot.most_common()))
