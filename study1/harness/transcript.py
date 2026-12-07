#!/usr/bin/env python3
"""Read a workflow run's calls: label, model, prompt, answer and the relayed chat line if any.

usage: transcript.py <run id or path to its .jsonl.gz> [label regex] [--full] [--json out.json]
A run made from recorded answers has no agent file for a reused call; those calls are absent here.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records

# Reads the published per-call records (transcripts/runs/<run>.jsonl.gz, see records.py). The original read the raw
# workflow folders of the agent harness, which are not published. The text of a relayed chat line is not published,
# so `relay` is a marker and not the line.


def load(wf):
    return records.load(wf)


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    full = '--full' in sys.argv
    t = load(a[0])
    rx = re.compile(a[1]) if len(a) > 1 else None
    if '--json' in sys.argv:
        json.dump(t, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)
    for label in sorted(t):
        if rx and not rx.search(label):
            continue
        r = t[label]
        print('=' * 8, label, '|', r['model'], '| relay:', repr((r['relay'] or '')[:60]))
        if full:
            print(r['prompt'])
            print('-' * 4, 'ANSWER')
        print(json.dumps(r['answer'], indent=1) if full else json.dumps(r['answer'])[:400])
