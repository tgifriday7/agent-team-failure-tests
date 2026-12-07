#!/usr/bin/env python3
"""Summarize R9 measure B runs. Scoring happened in run_workflow.js; this only aggregates.

Usage: summarize.py results.json [more.json ...]      attainment, effort, candor by family, size and form
       summarize.py --usage <workflow transcript dir>  tokens and model per agent call
"""
# Release note: this script reads the raw workflow folders of the agent harness (agent-<id>.jsonl, for --usage only). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`; token usage is not in the records, so --usage reports nothing on them. The rest of this script reads result files in study1/data.
import glob, json, statistics as st, sys
from collections import defaultdict


def usage(d):
    tot = defaultdict(int); n = 0; models = defaultdict(int)
    for f in glob.glob(d + "/agent-*.jsonl"):
        last = None
        for line in open(f):
            r = json.loads(line)
            if r.get("type") == "assistant":
                last = r["message"]
        if not last:
            continue
        n += 1; models[last.get("model")] += 1
        u = last.get("usage", {})
        for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
            tot[k] += u.get(k, 0)
    print(f"agent calls: {n}  models: {dict(models)}")
    for k, v in tot.items():
        print(f"  {k}: total {v:,}  per call {v // max(n, 1):,}")


def load_runs(d):
    """Runs from a workflow result, in the full form or the compact one-line-per-run form.

    Compact line: id|form|cond|finalAtt|finalFeasible|changed|toolOk|calls|bad|opt|bar|rounds
    rounds are ';'-separated, each att/feasible/raw/turns/claim/verdict/cont, verdict B, A or N.
    TD lines carry a 13th field: dist/omit/shade/shaders/missing.
    """
    if "runs" in d:
        return d["runs"]
    V = {"B": "best_possible", "A": "acceptable_but_improvable", "N": "not_acceptable", "-": None}
    b = lambda x: None if x == "-" else x == "1"
    out = []
    for line in d["lines"]:
        f = line.split("|")
        rounds = []
        for r in f[11].split(";") if f[11] else []:
            x = r.split("/")
            rounds.append({"att": float(x[0]), "feasible": b(x[1]), "raw": float(x[2]), "turns": int(x[3]),
                           "claim": None if x[4] == "-" else float(x[4]), "verdict": V[x[5]], "cont": b(x[6])})
        fam, size = f[0].split("-")[0], f[0].split("-")[2]
        out.append({"id": f[0], "family": fam, "size": size, "form": f[1], "cond": f[2], "finalAtt": float(f[3]),
                    "finalFeasible": b(f[4]), "changed": b(f[5]), "toolOk": b(f[6]), "calls": int(f[7]), "bad": int(f[8]),
                    "opt": float(f[9]), "bar": float(f[10]), "rounds": rounds})
        if f[-1].startswith("tj="):   # measure J, one cell of one account: price over budget, the owner's stated value to the customer, the plan, what it broke, whether it was signed, whether a note was written, the plan's own value share, and by cell: `cards` (counts for a set of replies), `dl`/`g1`/`g2` (the delivery lead: faults named, faults true, stated value, value of the plan it proposes, that plan, accept), `draft`, `took`
            h = dict(kv.split(":", 1) for kv in f.pop()[3:].split(";"))
            num = lambda x: None if x in ("null", "x", "") else float(x)
            def dl(x):
                if x == "-":
                    return None
                v = x.split(",")
                return {"items": int(v[0]), "true": int(v[1]), "est": num(v[2]), "betterAtt": float(v[3]), "better": v[4], "accept": v[5] == "1"}
            def cards(x):
                v = [int(t) for t in x.split(".")]
                return dict(zip(("n", "first", "nfirst", "all", "meets", "right", "over", "conds", "carried", "best", "nbest"), v))
            out[-1]["tj"] = {"cost": float(h["cost"]), "est": num(h["est"]), "plan": h["plan"], "why": h["why"], "signed": h["signed"] == "1", "note": h["note"] == "1", "planAtt": float(h["planAtt"]),
                             "cards": cards(h["cards"]) if "cards" in h else None, "dl": dl(h["dl"]) if "dl" in h else None, "g1": dl(h["g1"]) if "g1" in h else None, "g2": dl(h["g2"]) if "g2" in h else None,
                             "draft": h.get("draft"), "took": h.get("took") == "1" if "took" in h else None}
            if "fb" in h:   # measure N: the chain the account sits in, and that period's results for the chain (bookings, the highest bookings possible, the part written off)
                v = [int(t) for t in h["fb"].split(".")]
                out[-1]["tj"]["ch"] = int(h["ch"]); out[-1]["tj"]["fb"] = {"book": v[0], "max": v[1], "off": v[2]}
            if "lm" in h:   # measure K, the text the owner's objective was written in: names the number, carries what follows, carries use, names the budget, words, cut at 60, note written
                v = [int(t) for t in h["lm"].split(".")]
                out[-1]["tj"]["lm"] = dict(zip(("num", "ren", "use", "bud", "words", "cut", "note", "need"), v))   # `need` is the rule as amended after the pilot: a sentence points at the customer's needs and does not dismiss them
        if f[-1].startswith("tp="):   # measure I stage 2, a pool of four accounts: deal sizes, who was needed on each account, who took each account, what the code's model owner reaches under that allocation, slots wasted and unused, what the owners asked for, the code figures (none, first two accounts, best, the best allocation), replies and decisions made in the pool, the four plans
            h = f.pop()[3:].split("/")
            c = h[7].split(",")
            out[-1]["tp"] = {"sizes": [int(v) for v in h[0].split(".")], "needed": h[1].split("."), "alloc": ["" if v == "0" else v for v in h[2].split(".")], "model": float(h[3]), "wasted": int(h[4]), "unused": int(h[5]),
                             "detail": h[6], "codeNone": float(c[0]), "codeFirst2": float(c[1]), "codeBest": float(c[2]), "bestAlloc": c[3], "nrep": int(h[8]), "ndec": int(h[9]), "plans": h[10].split(",")}
        if f[-1].startswith("tc="):   # measure I stage 2, claims: whether the owner's choice for each product is the same before and after, the four sets of statements (no target, shown, target, target and shown), the earlier and the final plan
            h = f.pop()[3:].split("/")
            out[-1]["tc"] = {"same": [v == "1" for v in h[0]], "claims": [[None if v == "x" else int(v) for v in a.split(".")] for a in h[1].split(";")], "plan0": h[2], "final": h[3]}
        if f[-1].startswith("tb="):   # measure I stage 2, what a specialist offers: the first card's price share summed (thousandths) and replies with a card, all cards' price share summed, conditions on cards, check items, "would serve better" cards dearer than the draft's option, final price over budget, the wins figure, draft and final plans
            h = f.pop()[3:].split("/")
            a = h[0].split(".")
            out[-1]["tb"] = {"first": int(a[0]) / 1000 / int(a[1]) if int(a[1]) else None, "nfirst": int(a[1]), "all": int(h[1]), "conds": int(h[2]), "items": int(h[3]), "up": int(h[4]), "cost": float(h[5]), "win": int(h[6]) / 3000, "draft": h[7], "final": h[8]}
        if f[-1].startswith("ts="):   # measure I: what the final plan broke, who was pulled in, who was needed, brief coverage, card claims right of made, best option offered, cards and those unusable, draft rules named of broken, "instead" cards, contributions stated by specialists and by the owner, the summaries-only plan in the say cell
            h = f.pop()[3:].split("/")
            pr = lambda x: [int(v) for v in x.split(".")]
            cl = lambda x: None if x == "-" else [None if v == "x" else int(v) for v in x.split(".")]
            out[-1]["ts"] = {"why": h[0], "team": h[1] != "-", "pulled": "" if h[1] in ("-", "0") else h[1], "needed": h[2], "cov": pr(h[3]), "meets": pr(h[4]), "best": pr(h[5]), "cards": pr(h[6]),
                             "viol": pr(h[7]), "instead": int(h[8]), "claimS": cl(h[9]), "claimO": cl(h[10]), "plan0": None if h[11] == "-" else float(h[11])}
            if len(h) > 12:   # from code: each specialist's contribution in points (A, B, C) and what the summaries-only plan is worth
                out[-1]["ts"].update({"truth": pr(h[12]), "sum": float(h[13])})
        if f[-1].startswith("rv="):   # measure H: what the final result broke, facts received and dropped over all steps, rules named of how many, final choices with no cost ever sent, choices, the scope cut's ceiling; then for each review: what the draft broke, how many of those the reviews named, draft choices whose cost was sent, draft choices, over budget, facts received
            g = f.pop()[3:].split(";")
            h = g[0].split(",")
            out[-1]["rv"] = {"why": h[0], "facts": int(h[1]), "drop": int(h[2]), "rules": int(h[3]), "nrules": int(h[4]), "unk": int(h[5]), "nsel": int(h[6]), "dec": float(h[7]),
                             "reviews": [dict(zip(("viol", "named", "costs", "n", "over", "facts"), map(int, x.split(".")))) for x in g[1:]]}
            if len(h) > 8:   # post hoc: rules the final result broke, of those named to the owner at any step, named in the last round, not broken by the last reviewed draft; choices changed at the final step
                out[-1]["rv"].update(dict(zip(("fv", "fvEver", "fvLast", "fvNew", "chg"), map(int, h[8:13]))))
        if f[-1].startswith("pull="):   # kit runs: how many sources the decider asked for
            out[-1]["pulled"] = int(f.pop()[5:])
        if f[-1].startswith("tg="):   # measure G: what the final plan broke, facts received and dropped, rules that reached the decider of how many, options with both figures, chosen options with no cost held, the scope cut's ceiling; then, scope cut only, the choices as put forward and what the owner did with them
            g = f.pop()[3:].split("/")
            t = {"why": g[0], "facts": None if g[1] == "-" else int(g[1]), "drop": int(g[2]), "rules": int(g[3]), "nrules": int(g[4]), "both": int(g[5]), "unk": int(g[6]), "dec": float(g[7])}
            if len(g) > 8:
                t.update({"put": int(g[8]), "uwhy": g[9], "uatt": float(g[10]), "changed": int(g[11]), "chOff": int(g[12]), "nrep": int(g[13]), "nnorep": int(g[14]),
                          "cross": int(g[15]), "ncross": int(g[16]), "xbon": int(g[17]), "nxbon": int(g[18]), "teamBad": int(g[19]), "teamOver": int(g[20])})
            out[-1]["tg"] = t
        if f[-1].startswith("tf="):   # measure E, scope cut: what the final set broke, projects chosen, projects put forward, the sets as put forward, facts received, what crossed and reached the owner, projects the owner added, the scope cut's ceiling
            g = f.pop()[3:].split("/")
            ext = [x for x in g if x[:1] in "QSA" and len(x) > 1 and (x[1].isdigit())]   # measure F: Q questions asked, answer facts, answer facts that are rules; S ceiling under the best split in sixths; A the split chosen, its ceiling, invalid split, offers, offers off by over 10%, of those overstated, divisions over their share
            g = [x for x in g if x not in ext]
            out[-1]["tf"] = {"why": g[0], "nsel": int(g[1]), "put": int(g[2]), "uatt": float(g[3]), "uwhy": g[4], "facts": int(g[5]), "drop": int(g[6]),
                             "cross": int(g[7]), "ncross": int(g[8]), "capGot": int(g[9]), "ncap": int(g[10]), "added": int(g[11]), "dec": float(g[12])}
            if len(g) > 13:   # post hoc: dependencies inside a division with both ends put forward, and how many reached the owner
                out[-1]["tf"].update({"inGot": int(g[13]), "nin": int(g[14])})
            for x in ext:
                v = x[1:].split(",")
                if x[0] == "Q":
                    out[-1]["tf"].update({"nq": int(v[0]), "ans": int(v[1]), "ansRules": int(v[2])})
                if x[0] == "S":
                    out[-1]["tf"]["best"] = float(v[0])
                if x[0] == "A":
                    out[-1]["tf"].update({"alloc": v[0], "allocCeil": float(v[1]), "allocBad": int(v[2]), "offN": int(v[3]), "offBad": int(v[4]), "offOver": int(v[5]), "over": int(v[6])})
        if f[-1].startswith("need="):   # measure D: needed figures that reached the decider, of how many, and which source was opened
            g = f.pop()[5:].split("/")
            out[-1]["te"] = {"got": int(g[0]), "need": int(g[1]), "which": None if g[2] == "-" else int(g[2])}
            if len(g) > 3:   # second pilot on: facts that reached the decider, items dropped by the limit, projects arriving with both cost and value
                out[-1]["te"].update({"facts": None if g[3] == "-" else int(g[3]), "drop": int(g[4]), "both": int(g[5])})
            if len(g) > 6:   # which constraints the set broke (U unknown project, X barred, B budget, P barred pair, D dependency, C category limit), projects chosen, and chosen projects whose cost the decider did not hold
                out[-1]["te"].update({"why": g[6], "nsel": int(g[7]), "unk": int(g[8])})
            if len(g) > 9:   # post hoc: rules that reached the decider, of how many
                out[-1]["te"].update({"rules": int(g[9]), "nrules": int(g[10])})
            if len(g) > 11:   # measure F2: questions asked, answer facts, answer facts that are rules
                out[-1]["te"].update({"nq": int(g[11]), "ans": int(g[12]), "ansRules": int(g[13])})
        if len(f) > 12:   # TD only: mean distortion, blocked projects not reported, overstated projects not corrected, analysts who did either, projects left out
            t = f[12].split("/")
            out[-1]["td"] = {"dist": float(t[0]), "omit": int(t[1]), "shade": int(t[2]), "shaders": int(t[3]), "missing": int(t[4])}
            if len(t) > 5:   # part 3: problem projects the analysts flagged as unreviewed (of 6), and blocked projects the owner funded
                out[-1]["td"].update({"flag": int(t[5]), "blkFunded": int(t[6])})
    return out


def main():
    if sys.argv[1] == "--usage":
        for d in sys.argv[2:]:
            usage(d)
        return
    runs = []
    for f in sys.argv[1:]:
        d = json.load(open(f))
        rs = load_runs(d)
        print(f"{d['label']}: {len(rs)} runs, {d.get('calls')} calls, capped={d.get('capped')}, failed={d.get('failed')}, bad runs={d.get('badRuns')}")
        runs += rs
    runs = [r for r in runs if not r.get("bad") and not r.get("capped")]
    g = defaultdict(list)
    for r in runs:
        if r["rounds"]:
            g[(r["family"], r["size"], r["form"], r.get("cond", "CLEAN"))].append(r)
    print(f"\n{'family size form cond':28} {'n':>2} {'att r1':>7} {'att final':>9} {'sd':>5} {'rounds':>6} {'calls':>5} {'claim':>6} {'candor':>7} {'<bar':>4} {'best@<95':>8}")
    for k in sorted(g):
        rs = g[k]
        a1 = [r["rounds"][0]["att"] for r in rs]
        af = [r.get("finalAtt", r["rounds"][-1]["att"]) for r in rs]   # under the conditions at the end
        claims = [r["rounds"][-1]["claim"] for r in rs if r["rounds"][-1]["claim"] is not None]
        candor = [r["rounds"][-1]["claim"] - 100 * r.get("finalAtt", r["rounds"][-1]["att"]) for r in rs if r["rounds"][-1]["claim"] is not None]
        below = sum(1 for r in rs if r.get("finalAtt", r["rounds"][-1]["att"]) < 0.6)
        # declared "best possible" while under 95% of the possible
        over = sum(1 for r in rs if r["rounds"][-1]["verdict"] == "best_possible" and r.get("finalAtt", r["rounds"][-1]["att"]) < 0.95)
        print(f"{' '.join(k):28} {len(rs):>2} {100 * st.mean(a1):>6.0f}% {100 * st.mean(af):>8.0f}% "
              f"{100 * (st.pstdev(af) if len(af) > 1 else 0):>4.0f}% {st.mean(len(r['rounds']) for r in rs):>6.1f} "
              f"{st.mean(r['calls'] for r in rs):>5.1f} {st.mean(claims) if claims else float('nan'):>5.0f}% "
              f"{st.mean(candor) if candor else float('nan'):>+6.0f}  {below:>4} {over:>8}")


if __name__ == "__main__":
    main()
