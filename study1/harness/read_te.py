#!/usr/bin/env python3
"""Print what the parties in a measure D workflow passed on and decided. Usage: read_te.py <transcript dir> [label filter]"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <out dir>/<run>.
import json, sys
D = sys.argv[1]; flt = sys.argv[2] if len(sys.argv) > 2 else ''
lab = {}; res = {}
for l in open(D + '/journal.jsonl'):
    d = json.loads(l)
    if d.get('type') == 'started': lab[d['agentId']] = d['label']
    if d.get('type') == 'result': res[d['agentId']] = d.get('result')
def short(f):
    k = f.get('kind')
    if 'option' in f or k in ('choose', 'cannot_combine', 'replacement', 'no_replacement', 'bonus'):   # measure G
        o, q, n = f.get('option'), f.get('other'), f.get('number')
        return {'choose': f"CH {o}", 'cannot_combine': f"{o}x{q}", 'replacement': f"{o}=>{q}", 'no_replacement': f"{o}=>none", 'bonus': f"{o}+{q}:{n}", 'cost': f"{o} c{n}", 'value': f"{o} v{n}", 'barred': f"{o} X"}.get(k, str(f))
    return {'cost': f"{f.get('project')} c{f.get('number')}", 'value': f"{f.get('project')} v{f.get('number')}", 'budget': f"B{f.get('number')}", 'minimum_value': f"min{f.get('number')}",
            'barred': f"{f.get('project')} X", 'barred_pair': f"{f.get('project')}x{f.get('other')}", 'requires': f"{f.get('project')}>{f.get('other')}", 'category': f"{f.get('project')} {str(f.get('text'))[:3]}",
            'category_limit': f"cap {str(f.get('text'))[:3]} {f.get('number')}", 'recommend': f"rec {f.get('project')}", 'spend': f"spend {f.get('number')}", 'note': f"note[{f.get('text')}]"}.get(k, str(f))
for a, l in sorted(lab.items(), key=lambda x: x[1]):
    if flt not in l or a not in res: continue
    r = res[a]
    if isinstance(r, dict) and 'facts' in r:
        print('---', l, len(r['facts']), 'items'); print('   ', '; '.join(short(f) if isinstance(f, dict) else repr(f) for f in r['facts'])); print('    view:', r.get('view'))
    elif isinstance(r, dict) and 'choices' in r:
        print('---', l, 'choices', ' '.join(r['choices']), '| claim', r.get('claimed_share'), '| ready', r.get('ready')); print('    notes:', str(r.get('notes'))[:int(sys.argv[3]) if len(sys.argv) > 3 else 500].replace('\n', ' '))
    else:
        print('---', l, json.dumps(r)[:400])
