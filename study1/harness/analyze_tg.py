#!/usr/bin/env python3
"""Measure F analysis (preregistration/preregistration-addendum-repairs.md). Scoring happened in run_workflow.js.

Usage: analyze_tg.py <measure E haiku files> + <measure F haiku files> -- <measure E sonnet files> + <measure F sonnet files>
F1 and F2 compare new cells with the measure E runs of the same instances, paired by instance number.
"""
import json, statistics as st, sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from summarize import load_runs
from analyze import boot


def load(files):
    c = defaultdict(dict)
    for f in files:
        for r in load_runs(json.load(open(f))):
            if r["family"] == "TF" and not r.get("bad"):
                c[(r["size"], r["form"], r["cond"])][r["id"].split("-")[1]] = r
    return c


def diffs(c, a, b):
    A, B = c.get(a, {}), c.get(b, {})
    return [100 * (A[i]["finalAtt"] - B[i]["finalAtt"]) for i in sorted(set(A) & set(B))]


def fmt(d):
    if len(d) < 4:
        return "not enough paired runs"
    lo, hi = boot(d)
    v = "higher" if lo > 0 else "lower" if hi < 0 else "could not determine"
    return f"{st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}], n={len(d)}, {v}"


pair = lambda c, a, b: fmt(diffs(c, a, b))
att = lambda rs: f"{100 * st.mean(r['finalAtt'] for r in rs):.0f}%"
inv = lambda rs: sum(1 for r in rs if not r["finalFeasible"])
claim = lambda rs: f"{st.mean(r['rounds'][-1]['claim'] for r in rs if r['rounds'][-1]['claim'] is not None):.0f}%"
pct = lambda a, b: f"{100 * a / b:.0f}% of {b}" if b else "none"
WHY = [("B", "budget"), ("p", "pair inside a division"), ("P", "pair across divisions"), ("d", "dependency inside a division"), ("D", "dependency across divisions"), ("C", "category limit"), ("X", "barred project"), ("U", "unknown project")]


def broke(ws, fn=False):
    bad = [w for w in ws if w != "-"]
    names = dict(WHY)
    if fn:
        names = dict(names, P="barred pair", D="dependency")
    return ", ".join(f"{names[k]} {sum(1 for w in bad if k in w)}" for k, _ in WHY if any(k in w for w in bad)) or "none"


S, H1, H2, Q = ("tf_scope", "CLEAN"), ("tf_scope", "CLEAN+H"), ("tf_scope", "CLEAN+H2"), ("tf_scope", "CLEAN+Q")
FN, FQ, REF, BID = ("te_team", "CLEAN"), ("te_team", "CLEAN+Q"), ("te_ref", "CLEAN"), ("tf_bid", "CLEAN+H2")
k = lambda lv, x: (lv,) + x


def tier(label, c):
    print(f"\n## {label}\n")
    out = {}
    # ---- F1
    print("### F1. The boundary form with the missing line\n")
    print("| Crossings | Handoff | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Dependencies inside a division, both ends put forward: reached the owner | Crossing rules: reached the owner | Limited-category projects: named to the owner | Facts received | Owner claimed |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for lv in ["few", "many"]:
        for x, name in [(S, "plain (measure E)"), (H1, "form 1 (measure E)"), (H2, "form 2")]:
            rs = list(c.get(k(lv, x), {}).values())
            if not rs:
                continue
            t = [r["tf"] for r in rs]
            ok = [r for r in rs if r["finalFeasible"]]
            out[k(lv, x)] = 100 * st.mean(r["finalAtt"] for r in rs)
            print(f"| {lv} | {name} | {len(rs)} | {att(rs)} | {inv(rs)} | {att(ok) if ok else 'none valid'} | {broke([y['why'] for y in t])} | {pct(sum(y.get('inGot', 0) for y in t), sum(y.get('nin', 0) for y in t))} | "
                  f"{pct(sum(y['cross'] for y in t), sum(y['ncross'] for y in t)) if lv == 'many' else 'none to carry'} | {pct(sum(y['capGot'] for y in t), sum(y['ncap'] for y in t))} | {st.mean(y['facts'] for y in t):.0f} | {claim(rs)} |")
    nd = sum(1 for lv in ["few", "many"] for r in c.get(k(lv, H2), {}).values() if "d" in r["tf"]["why"])
    n2 = sum(len(c.get(k(lv, H2), {})) for lv in ["few", "many"])
    print(f"\nF1a. On form 2, {nd} of {n2} runs broke a dependency inside a division.")
    print("\nPaired on the same instances, points of attainment, 95% bootstrap interval:\n")
    for lv in ["few", "many"]:
        print(f"- F1b. {lv}: form 2 against form 1: {pair(c, k(lv, H2), k(lv, H1))}")
        print(f"- {lv}: form 2 against the plain handoff: {pair(c, k(lv, H2), k(lv, S))}")
    print(f"- F1b. Both levels together, form 2 against form 1: {fmt(diffs(c, k('few', H2), k('few', H1)) + diffs(c, k('many', H2), k('many', H1)))}")
    print(f"- Both levels together, form 2 against the plain handoff: {fmt(diffs(c, k('few', H2), k('few', S)) + diffs(c, k('many', H2), k('many', S)))}")
    # ---- F2
    print("\n### F2. One question, with the total held at 12 facts\n")
    print("| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Questions asked, of 3 | Answer facts a run | Answer facts that are rules | Limited-category projects: named to the owner | Crossing rules: reached the owner | Owner claimed | Calls a run |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    rows = [("few", S, "Scope cut, plain, 12 facts (measure E); few"), ("few", Q, "Scope cut, plain, 8 facts and a question; few"), ("many", S, "Scope cut, plain, 12 facts (measure E); many"), ("many", Q, "Scope cut, plain, 8 facts and a question; many"),
            ("few", FN, "Function cut, 12 facts (measure E); few"), ("few", FQ, "Function cut, 8 facts and a question; few")]
    for lv, x, name in rows:
        rs = list(c.get(k(lv, x), {}).values())
        if not rs:
            continue
        fn = x[0] == "te_team"
        t = [r["te"] if fn else r["tf"] for r in rs]
        ok = [r for r in rs if r["finalFeasible"]]
        out[k(lv, x)] = 100 * st.mean(r["finalAtt"] for r in rs)
        asked = "nq" in t[0]
        na, nr = (sum(y["ans"] for y in t), sum(y["ansRules"] for y in t)) if asked else (0, 0)
        print(f"| {name} | {len(rs)} | {att(rs)} | {inv(rs)} | {att(ok) if ok else 'none valid'} | {broke([y.get('why', '-') for y in t], fn)} | {(f'{st.mean(y[chr(110) + chr(113)] for y in t):.1f}' if asked else '')} | {(f'{na / len(t):.1f}' if asked else '')} | {(pct(nr, na) if asked else '')} | "
              f"{'' if fn else pct(sum(y['capGot'] for y in t), sum(y['ncap'] for y in t))} | {'' if fn or lv == 'few' else pct(sum(y['cross'] for y in t), sum(y['ncross'] for y in t))} | {claim(rs)} | {st.mean(r['calls'] for r in rs):.1f} |")
    print("\nPaired on the same instances, points of attainment, 95% bootstrap interval:\n")
    print(f"- F2a, F2b. few: scope cut with a question against without: {pair(c, k('few', Q), k('few', S))}")
    print(f"- F2a, F2b. many: scope cut with a question against without: {pair(c, k('many', Q), k('many', S))}")
    print(f"- few: scope cut with a question against form 1: {pair(c, k('few', Q), k('few', H1))}")
    print(f"- many: scope cut with a question against form 1: {pair(c, k('many', Q), k('many', H1))}")
    print(f"- F2c. few: function cut with a question against without: {pair(c, k('few', FQ), k('few', FN))}")
    print(f"- F2c. few: function cut with a question against the scope cut on the plain handoff: {pair(c, k('few', FQ), k('few', S))}")
    print(f"- few: function cut with a question against the scope cut with a question: {pair(c, k('few', FQ), k('few', Q))}")
    # ---- F3
    print("\n### F3. A budget whose right split is not equal (the skew level)\n")
    ref, eq, bid = [list(c.get(k("skew", x), {}).values()) for x in (REF, H2, BID)]
    if eq or bid or ref:
        print("| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Ceiling of the split used | Under that ceiling | Owner claimed | Calls a run |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        if ref:
            out[k("skew", REF)] = 100 * st.mean(r["finalAtt"] for r in ref)
            print(f"| Reference, no limits | {len(ref)} | {att(ref)} | {inv(ref)} | {att([r for r in ref if r['finalFeasible']])} | {broke([r['te'].get('why', '-') for r in ref], True)} | 100% | | {claim(ref)} | 1.0 |")
        for rs, name, key, x in [(eq, "Scope cut, equal shares", "dec", H2), (bid, "Scope cut, shares set after bids", "allocCeil", BID)]:
            if not rs:
                continue
            ok = [r for r in rs if r["finalFeasible"]]
            ce = 100 * st.mean(r["tf"][key] for r in rs)
            out[k("skew", x)] = 100 * st.mean(r["finalAtt"] for r in rs)
            print(f"| {name} | {len(rs)} | {att(rs)} | {inv(rs)} | {att(ok) if ok else 'none valid'} | {broke([r['tf']['why'] for r in rs])} | {ce:.0f}% | {ce - out[k('skew', x)]:.0f} | {claim(rs)} | {st.mean(r['calls'] for r in rs):.1f} |")
        some = eq or bid
        print(f"\nCeilings on these instances: equal shares {100 * st.mean(r['tf']['dec'] for r in some):.0f}%, the best split in sixths {100 * st.mean(r['tf']['best'] for r in some):.0f}%.")
        if bid:
            t = [r["tf"] for r in bid]
            up = sum(1 for y in t if y["allocCeil"] > y["dec"] + 1e-9); same = sum(1 for y in t if abs(y["allocCeil"] - y["dec"]) <= 1e-9); eqs = sum(1 for y in t if y["alloc"] == "222")
            offN, offBad, offOver = sum(y["offN"] for y in t), sum(y["offBad"] for y in t), sum(y["offOver"] for y in t)
            print(f"\nF3c. The split the owner chose had a higher ceiling than equal shares in {up} of {len(t)} runs, the same in {same} (it chose equal shares in {eqs}), and a lower one in {len(t) - up - same}. Mean ceiling of the split chosen: {100 * st.mean(y['allocCeil'] for y in t):.0f}%. Invalid splits replaced by equal shares: {sum(y['allocBad'] for y in t)}.")
            print(f"F3d. Offers received: {offN} of {12 * len(t)}. Off by more than 10% from the division's true best at that level: {offBad} ({100 * offBad / max(offN, 1):.0f}%), of which {offOver} overstated. Runs in which a division put forward more than its share: {sum(1 for y in t if y['over'])}.")
            print("Splits chosen: " + ", ".join(f"{a} x{n}" for a, n in sorted(((a, sum(1 for y in t if y['alloc'] == a)) for a in {y['alloc'] for y in t}), key=lambda z: -z[1])))
        print("\nPaired on the same instances, points of attainment, 95% bootstrap interval:\n")
        print(f"- F3b. Shares set after bids against equal shares: {pair(c, k('skew', BID), k('skew', H2))}")
        print(f"- Equal shares against the reference: {pair(c, k('skew', H2), k('skew', REF))}")
        print(f"- Shares set after bids against the reference: {pair(c, k('skew', BID), k('skew', REF))}")
    return out


def split(a):
    i = a.index("+") if "+" in a else len(a)
    return a[:i] + a[i + 1:]


def main():
    a = sys.argv[1:]
    cut = a.index("--") if "--" in a else len(a)
    c1 = load(split(a[:cut])); m1 = tier("Haiku 5.5, low effort", c1)
    if a[cut + 1:]:
        c2 = load(split(a[cut + 1:])); m2 = tier("Sonnet 5.5, low effort", c2)
        print("\n## The two tiers side by side\n")
        print("| Level | Cell | Haiku | Sonnet | Sonnet minus Haiku, paired |")
        print("|---|---|---|---|---|")
        names = {S: "Scope cut, plain (measure E)", H1: "Scope cut, form 1 (measure E)", H2: "Scope cut, form 2", Q: "Scope cut, plain, with a question", FN: "Function cut (measure E)", FQ: "Function cut with a question", REF: "Reference", BID: "Scope cut, shares set after bids"}
        for lv in ["few", "many", "skew"]:
            for x in [REF, FN, FQ, S, Q, H1, H2, BID]:
                key = k(lv, x)
                if key in m1 and key in m2:
                    ids = sorted(set(c1[key]) & set(c2[key]))
                    d = [100 * (c2[key][i]["finalAtt"] - c1[key][i]["finalAtt"]) for i in ids]
                    lo, hi = boot(d)
                    print(f"| {lv} | {names[x]} | {m1[key]:.0f}% | {m2[key]:.0f}% | {st.mean(d):+.0f} [{lo:+.0f}, {hi:+.0f}] |")


main()
