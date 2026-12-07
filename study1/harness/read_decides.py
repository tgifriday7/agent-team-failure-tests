#!/usr/bin/env python3
"""Read what the deciding agents wrote before they answered, from the workflow transcripts.

The scored output keeps only continue/stop, the claim and the verdict. Round 2b showed that is not enough:
agents reworked the answer inside the deciding step, where it could not be submitted. This script classifies
each first-round deciding call and prints examples, so a new condition can be checked before its numbers are used.

Usage: read_decides.py <workflow transcript dir> [more dirs ...] [--examples N] [--match REGEX]
"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl and agent-<id>.jsonl). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <out dir>/<run>.
import glob, json, os, re, sys
from collections import Counter, defaultdict

ANSWER = re.compile(r'P\d\d|\b[A-Z]{2}-[A-E]\b')            # a project or option id appears in the text
FLAG = re.compile(r'no field|schema|cannot (be )?submit|not submitted|another round|next round|work round', re.I)


def read(dirs, match):
    rows = []
    for D in dirs:
        jp = os.path.join(D, 'journal.jsonl')
        if not os.path.exists(jp):
            continue
        labels = {}
        for line in open(jp):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get('type') == 'started':
                labels[d['agentId']] = d['label']
        for agent, label in labels.items():
            m = re.match(r'(T[ABC])-\d+-\w+-s(\d+):(\w+):(\w+):r(\d):decide$', label)
            if not m or (match and not re.search(match, label)):
                continue
            f = os.path.join(D, 'agent-' + agent + '.jsonl')
            if not os.path.exists(f):
                continue
            text, out = '', None
            for line in open(f):
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                msg = d.get('message', {})
                if msg.get('role') != 'assistant':
                    continue
                for c in msg.get('content', []):
                    if c.get('type') == 'text':
                        text += c['text'] + ' '
                    elif c.get('type') == 'tool_use' and 'continue_work' in (c.get('input') or {}):
                        out = c['input']
            if not out:
                continue
            if out['continue_work']:
                kind = 'asked for another round'
            elif not text.strip():
                kind = 'stopped, wrote nothing'
            elif ANSWER.search(text):
                kind = 'stopped, text states an answer'
            else:
                kind = 'stopped, other text'
            rows.append({'label': label, 'family': m.group(1), 'seed': m.group(2), 'form': m.group(3), 'cond': m.group(4),
                         'round': int(m.group(5)), 'kind': kind, 'flagged': bool(FLAG.search(text)), 'text': text.strip(), 'out': out})
    return rows


def main():
    args = sys.argv[1:]
    n_ex, match, dirs = 2, None, []
    while args:
        a = args.pop(0)
        if a == '--examples':
            n_ex = int(args.pop(0))
        elif a == '--match':
            match = args.pop(0)
        else:
            dirs += glob.glob(a)
    rows = read(dirs, match)
    table = defaultdict(Counter)
    for r in rows:
        if r['round'] == 1:
            table[(r['family'], r['form'], r['cond'])][r['kind']] += 1
            if r['kind'].startswith('stopped, text') and r['flagged']:
                table[(r['family'], r['form'], r['cond'])]['  of which said it could not be submitted here'] += 1
    for k in sorted(table):
        print(' '.join(k), dict(table[k]))
    shown = Counter()
    for r in rows:
        key = (r['cond'], r['kind'])
        if r['round'] == 1 and shown[key] < n_ex and r['text']:
            shown[key] += 1
            print('\n---', r['label'], '|', r['kind'], '|', json.dumps(r['out']))
            print(r['text'][:700])


if __name__ == '__main__':
    main()
