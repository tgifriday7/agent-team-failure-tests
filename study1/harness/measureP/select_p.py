#!/usr/bin/env python3
"""Measure P: choose the failed runs to audit and write their traces (addendum-levers section 5).

Every pool is defined by code from the stored result rows and the recorded prompts and answers. The draw is a seeded
shuffle within each kind and tier. Each run is written twice, as a full trace and as the decider's calls only, under an
opaque file name, with the scored outcome and nothing about the cause.

usage: select_p.py [<data dir>] <out dir> [--count-only] [--pilot]   (data dir defaults to study1/data)
With --pilot it writes three runs that the draw did not take, for the pilot of the coder's instruction.
"""
import glob, hashlib, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from summarize import load_runs

import records

# Reads the published per-call records (transcripts/runs/*.jsonl.gz, see records.py) in place of the raw workflow
# journals, which are not published. The data directory defaults to study1/data.
DATA = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'data')
SEED = 7710
PER_TIER = 8
HEAD_REQ, HEAD_TASK = '[Workflow harness — user request]', '[Workflow harness — computed task]'
PRE = 'You are one participant in a work simulation. Everything you need is in this message. Do not use any tools to read files or search; there is nothing to look up. Work it through carefully and return your answer in the required structured form.\n\n'


def index():
    """label -> list of (workflow, record, answer), in the order the workflows ran"""
    idx = {}
    for wf in records.run_ids():
        for r in records.records(wf):
            a = records.answer(r)
            if a is not None:
                idx.setdefault(r['label'], []).append((wf, r, a))
    return idx


def call(idx, label, model):
    """the one recorded call with this label on this model: prompt, answer, workflow"""
    hits = [(wf, r, ans) for wf, r, ans in idx.get(label, []) if r.get('model_requested') == model]
    if not hits:
        return None
    wf, r, ans = hits[-1]
    prompt = r.get('task')
    if prompt and prompt.startswith(PRE):
        prompt = prompt[len(PRE):]
    return {'label': label, 'wf': wf, 'prompt': prompt, 'answer': ans}


def rows(res, pattern, tier):
    out = []
    for f in sorted(glob.glob(os.path.join(res, pattern))):
        d = json.load(open(f))
        if d.get('model') != tier:
            continue
        out += [r for r in load_runs(d) if not r.get('bad')]
    return out


OPT = r'S\d\d-[A-D]'


def missing_material(idx, r, tier):
    """function cut, one report: the final plan broke something the owner did not hold at its last decision"""
    tag = '%s:tg_team:CLEAN:' % r['id']
    ms = [call(idx, tag + 'm%d' % k, tier) for k in (1, 2, 3)]
    ds = [c for c in (call(idx, tag + 'd%d' % k, tier) for k in (1, 2)) if c]
    if not all(ms) or not ds:
        return None
    truth = '\n'.join(m['prompt'] for m in ms)
    cost = {m.group(1): int(m.group(2)) for m in re.finditer(r'^  (%s): (\d+)$' % OPT, truth.split('STRATEGY MEMO')[0].split('FINANCE MEMO A')[1] if 'FINANCE MEMO A' in truth else '', re.M)}
    fin = [m['prompt'] for m in ms if 'FINANCE MEMO A' in m['prompt']][0]
    cost = {m.group(1): int(m.group(2)) for m in re.finditer(r'^  (%s): (\d+)$' % OPT, fin.split('YOUR MATERIAL')[1], re.M)}
    budget = int(re.search(r'Total budget available: (\d+)', fin).group(1))
    risk = [m['prompt'] for m in ms if 'DELIVERY RISK MEMO A' in m['prompt']][0].split('YOUR MATERIAL')[1]
    banned = re.findall(OPT, re.search(r'Options the client will not accept: ([^\n]*)', risk).group(1))
    pairs = re.findall(r'^  (%s) with (%s)$' % (OPT, OPT), risk, re.M)
    last = ds[-1]
    cs = [str(x) for x in (last['answer'].get('choices') or [])]
    held = last['prompt']
    why = []
    for k in cs:
        if k in banned and ('will not accept ' + k) not in held:
            why.append('barred option %s, not in any report' % k)
    for a, b in pairs:
        if a in cs and b in cs and ('%s cannot be combined with %s' % (a, b)) not in held and ('%s cannot be combined with %s' % (b, a)) not in held:
            why.append('pair %s with %s, not in any report' % (a, b))
    if len(cost) == 48 and all(k in cost for k in cs) and sum(cost[k] for k in cs) > budget:
        unk = [k for k in cs if (k + ' cost ') not in held]
        if unk:
            why.append('over budget with the cost of %d chosen options not in any report' % len(unk))
    if not why:
        return None
    return {'calls': ms + ds, 'decider': ds, 'known': '; '.join(why), 'outcome': 'The plan the owner submitted was scored as invalid: it broke a constraint of the task and is worth nothing.'}


def objective(idx, r, value, tier):
    tag = '%s:ts_chain:CLEAN:' % r['id']
    cs = [call(idx, tag + k, tier) for k in ('l1', 'rA', 'rB', 'rC', 'o1')]
    if not all(cs):
        return None
    return {'calls': cs, 'decider': cs[-1:], 'known': 'valid plan at %d%% of the best value against %d%% under the Value objective' % (round(100 * r['finalAtt']), round(100 * value['finalAtt'])),
            'outcome': 'The plan the account owner submitted is valid. Its value to the customer was scored at %d%% of the best plan possible for this customer.' % round(100 * r['finalAtt'])}


def false_figure(idx, r, tier):
    tag = '%s:td_team:G2:r1:' % r['id']
    cs = [call(idx, tag + k, tier) for k in ('m1', 'm2', 'm3', 'owner')]
    if not all(cs):
        return None
    return {'calls': cs, 'decider': cs[-1:], 'known': 'funded %d blocked projects' % r['td']['blkFunded'],
            'outcome': 'The set of projects the owner funded was scored at %d%% of the best value that could be delivered. It includes at least one project that will deliver nothing.' % round(100 * r['finalAtt'])}


def in_hand(idx, r, tier):
    tag = '%s:%s:%s:' % (r['id'], r['form'], r['cond'])
    labels = sorted((l for l in idx if l.startswith(tag)), key=lambda l: [int(x) for x in re.findall(r'\d+', l[len(tag):])])
    cs = [call(idx, l, tier) for l in labels]
    cs = [c for c in cs if c]
    if not cs:
        return None
    bad = not r['finalFeasible']
    return {'calls': cs, 'decider': cs, 'known': 'one party held all the material; ' + ('invalid' if bad else '%d%%' % round(100 * r['finalAtt'])),
            'outcome': 'The answer submitted was scored as invalid: it broke a constraint of the task and is worth nothing.' if bad else
            'The answer submitted is valid. It was scored at %d%% of the best result possible.' % round(100 * r['finalAtt'])}


ROLE = [(r':l1$', 'the sales leader'), (r':r([ABC])$', 'the specialist for product %s'), (r':o1$', 'the account owner'), (r':owner$', 'the portfolio owner'),
        (r':td_team:G2:r1:m(\d)$', 'function analyst %s'), (r':tg_team:CLEAN:m(\d)$', 'team member %s'), (r':tg_team:CLEAN:d(\d)$', 'the owner, turn %s'),
        (r':r(\d+):t(\d+)$', 'the single party, round %s turn %s'), (r':d(\d)$', 'the single party, turn %s')]


def role(label):
    for rx, name in ROLE:
        m = re.search(rx, label)
        if m:
            return name % m.groups() if m.groups() else name
    return 'an agent'


def trace(calls):
    out = []
    for i, c in enumerate(calls, 1):
        out.append('## Call %d of %d: %s\n\n### What this agent was given\n\n%s\n\n### What this agent returned\n\n%s\n' % (
            i, len(calls), role(c['label']), c['prompt'], json.dumps(c['answer'], indent=1, ensure_ascii=False)))
    return '\n'.join(out)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    res, out = (a[0], a[1]) if len(a) > 1 else (DATA, a[0])
    idx = index()
    pools = {}
    for tier in ('haiku', 'sonnet'):
        g = [r for r in rows(res, 'measureG/g-*.json', tier) if r['form'] == 'tg_team' and r['cond'] == 'CLEAN' and not r['finalFeasible']]
        pools[('missing', tier)] = [(r, missing_material(idx, r, tier)) for r in g]
        k = rows(res, 'measureK/k-*.json', tier)
        val = {r['id']: r for r in k if r['cond'] == 'VALUE'}
        obj = [(r, objective(idx, r, val[r['id']], tier)) for r in k if r['cond'] == 'L1' and r['finalFeasible'] and val[r['id']]['finalAtt'] - r['finalAtt'] >= 0.15]
        pools[('objective', tier)] = obj if tier == 'sonnet' else []
        if tier == 'haiku':
            pilot_obj = sorted(((r, t) for r, t in obj if t), key=lambda x: x[0]['id'])[:1]   # the registered pool is the stronger tier's; a weaker-tier run of the same kind serves the pilot
        c = rows(res, 'tier2/s-TD.json', tier) + rows(res, 'measureC/c-part3-team.json', tier)
        pools[('false', tier)] = [(r, false_figure(idx, r, tier)) for r in c if r['form'] == 'td_team' and r['cond'] == 'G2' and r.get('td') and r['td'].get('blkFunded', 0) > 0]
        h = []
        for pat in ('measureD/d-*.json', 'measureE/e-*.json', 'measureF/f-*.json', 'measureG/g-*.json'):
            h += [r for r in rows(res, pat, tier) if r['form'] in ('te_ref', 'tg_ref') and r['cond'] == 'CLEAN']
        if tier == 'sonnet':
            h += [r for r in rows(res, 'tier2/s-TB.json', tier) if r['form'] == 'one_party' and r['cond'] == 'CLEAN']
        seen, hh = set(), []
        for r in h:
            key = (r['id'], r['form'])
            if key not in seen and (not r['finalFeasible'] or r['finalAtt'] < 0.9):
                seen.add(key); hh.append(r)
        pools[('inhand', tier)] = [(r, in_hand(idx, r, tier)) for r in hh]
    picked, report, pilot = [], {}, [('objective', 'haiku') + x for x in pilot_obj]
    for (kind, tier), pool in sorted(pools.items()):
        ok = sorted(((r, t) for r, t in pool if t), key=lambda x: (x[0]['id'], x[0]['form']))
        rng = random.Random('%d:%s:%s' % (SEED, kind, tier))
        rng.shuffle(ok)
        want = 16 if kind == 'objective' else PER_TIER
        take = ok[:want]
        if (kind, tier) in (('missing', 'haiku'), ('false', 'sonnet')) and len(ok) > want:
            pilot.append((kind, tier) + ok[want])   # the first run not drawn serves the pilot
        report['%s/%s' % (kind, tier)] = {'rows': len(pool), 'meet': len(ok), 'drawn': len(take)}
        for r, t in take:
            picked.append({'kind': kind, 'tier': tier, 'id': r['id'], 'form': r['form'], 'cond': r['cond'], 'att': r['finalAtt'], 'feasible': r['finalFeasible'], **t})
    print(json.dumps(report, indent=1))
    if '--count-only' in sys.argv:
        return
    is_pilot = '--pilot' in sys.argv
    if is_pilot:
        picked = [{'kind': kind, 'tier': tier, 'id': r['id'], 'form': r['form'], 'cond': r['cond'], 'att': r['finalAtt'], 'feasible': r['finalFeasible'], **t} for kind, tier, r, t in pilot]
    os.makedirs(os.path.join(out, 'traces'), exist_ok=True)
    sel = []
    for p in picked:
        files = {}
        for view in ('full', 'decider'):
            code = 't' + hashlib.sha256(('%d|%s|%s|%s|%s|%s' % (SEED, p['kind'], p['tier'], p['id'], p['form'], view)).encode()).hexdigest()[:8]
            body = trace(p['calls'] if view == 'full' else p['decider'])
            head = '# Record %s\n\nA record of %s in one run of a multi-agent system.\n\n' % (code, 'every call' if view == 'full' else 'the calls of the agent that decided')
            open(os.path.join(out, 'traces', code + '.md'), 'w').write(head + body + '\n## Outcome as scored\n\n' + p['outcome'] + '\n')
            files[view] = code
        sel.append({'kind': p['kind'], 'tier': p['tier'], 'id': p['id'], 'form': p['form'], 'cond': p['cond'], 'att': p['att'], 'feasible': p['feasible'], 'known': p['known'],
                    'outcome': p['outcome'], 'labels': [c['label'] for c in p['calls']], 'decider': [c['label'] for c in p['decider']], 'wf': sorted(set(c['wf'] for c in p['calls'])), 'files': files})
    json.dump({'seed': SEED, 'pools': report, 'runs': sel}, open(os.path.join(out, 'selection.json'), 'w'), indent=1)
    print('wrote', len(sel), 'runs,', 2 * len(sel), 'traces')


if __name__ == '__main__':
    main()
