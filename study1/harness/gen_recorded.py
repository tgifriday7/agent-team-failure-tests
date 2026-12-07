"""Builds a workflow script with earlier recorded answers embedded, so that those calls are not made again.

The harness reuses a recorded answer when CFG.recorded holds the call's label. This tool collects answers from the
journals of earlier workflows and writes run_workflow.js with CFG set to the given args plus that map.

Usage: gen_recorded.py <out.js> '<args json>' <model>:<label regex> [<model>:<label regex> ...] [--drop <label regex>]
Sources are applied in order, and a later source replaces an earlier one for the same label. A label that has two
different recorded answers on the same model stops the build unless --latest is given, which keeps the later journal's.
"""
import sys, json, re, os, glob, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records

# Reads the published per-call records (transcripts/runs/*.jsonl.gz, see records.py) in place of the raw workflow
# journals, which are not published. Run order comes from transcripts/runs-manifest.jsonl when present. A call that an
# earlier run reused from a recording has no record of its own; its answer is found in the run that first made it.

def journals():
    out = []
    for wf in records.run_ids():
        model, res = None, {}
        for r in records.records(wf):
            model = model or r.get('model_requested')
            a = records.answer(r)
            if a is not None:
                res[r['label']] = a
        out.append((wf, model, res))
    return out

def collect(sources, drop=None, latest=False, only_wf=None):
    J = journals(); rec = {}; src = {}
    for s in sources:
        model, rx = s.split(':', 1); rx = re.compile(rx); seen = {}
        for wf, m, res in J:
            if m != model or (only_wf and wf not in only_wf): continue
            for k, v in res.items():
                if not rx.search(k): continue
                if k in seen and json.dumps(seen[k][1], sort_keys=True) != json.dumps(v, sort_keys=True) and not latest:
                    raise SystemExit('two different recorded answers for %s on %s: %s and %s' % (k, model, seen[k][0], wf))
                seen[k] = (wf, v)
        for k, (wf, v) in seen.items(): rec[k] = v; src[k] = wf + ':' + model
    if drop:
        d = re.compile(drop)
        for k in [k for k in rec if d.search(k)]: del rec[k]; del src[k]
    return rec, src

if __name__ == '__main__':
    a = sys.argv[1:]
    drop = None; latest = False; only = None
    if '--drop' in a: i = a.index('--drop'); drop = a[i + 1]; del a[i:i + 2]
    if '--latest' in a: a.remove('--latest'); latest = True
    if '--wf' in a: i = a.index('--wf'); only = set(a[i + 1].split(',')); del a[i:i + 2]
    out, args, sources = a[0], json.loads(a[1]), a[2:]
    rec, src = collect(sources, drop, latest, only)
    args['recorded'] = rec
    here = os.path.dirname(os.path.abspath(__file__))
    s = open(here + '/run_workflow.js').read()
    assert s.count('const CFG = args || {}') == 1
    s = s.replace('const CFG = args || {}', 'const CFG = ' + json.dumps(args))
    open(out, 'w').write(s)
    wfs = sorted(set(src.values()))
    print(json.dumps({'out': out, 'recorded': len(rec), 'bytes': len(s), 'from': wfs, 'harness': hashlib.sha256(open(here + '/run_workflow.js', 'rb').read()).hexdigest()[:16]}))
