#!/usr/bin/env python3
"""Read the extracted agent-call records that replace the raw workflow transcripts in this release.

The study was run inside an agent harness that kept one folder per workflow run (journal.jsonl plus one
agent-<id>.jsonl and agent-<id>.meta.json per call). Those raw folders are not published. What is published is
one gzipped JSON-lines file per run, transcripts/runs/<run>.jsonl.gz, with one record per agent call:

  run, call, label, model_requested, model_served, date, relayed_request, task, turns

`task` is the text the agent received with the harness wrapper removed. `turns` is a list of
{"text": ...}, {"tool": ..., "input": ...} and {"tool_result": ...} items. The answer the harness scored is the
input of the last StructuredOutput tool call. Records named `journal` are per-run stubs and carry nothing.
The text of a relayed chat line is not published; `relayed_request` only says whether one was present.

Run order: the raw tools ordered runs by folder time. Here runs are ordered by the timestamp in
transcripts/runs-manifest.jsonl when that file is present, and otherwise by date and run id, which can differ
from the original order within a day. Tools that keep the latest of two answers for one label depend on it.

Command line:
  records.py list                          run ids in order
  records.py materialize <run> <out dir>   write <out dir>/<run>/journal.jsonl and agent-<call>.jsonl in the
                                           raw shape (started/result events; a user message holding the task and
                                           assistant messages holding the turns), so tools that take a workflow
                                           folder or a journal path can read a published run. Token usage is not
                                           in the records and is absent.
"""
import glob, gzip, json, os, sys
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
RUNS = Path(os.environ.get('R9_RUNS', STUDY / 'transcripts' / 'runs'))
MANIFEST = Path(os.environ.get('R9_MANIFEST', RUNS.parent / 'runs-manifest.jsonl'))


def run_ids():
    ids = [Path(f).name[:-len('.jsonl.gz')] for f in glob.glob(str(RUNS / '*.jsonl.gz'))]
    order = {}
    if MANIFEST.exists():
        for line in open(MANIFEST):
            try:
                m = json.loads(line)
            except ValueError:
                continue
            # the raw tools sorted run folders by modification time, which is when a run finished
            t = m.get('timestamp')
            if t:
                from datetime import datetime, timedelta
                t = (datetime.fromisoformat(t.replace('Z', '+00:00')) + timedelta(milliseconds=m.get('durationMs') or 0)).isoformat()
            order[m.get('runId')] = t or ''
    if order:
        return sorted(ids, key=lambda r: (order.get(r, '9999'), r))
    dates = {}
    for r in ids:
        for rec in records(r):
            if rec.get('date'):
                dates[r] = rec['date']
                break
    return sorted(ids, key=lambda r: (dates.get(r, '9999'), r))


def records(run):
    p = Path(run)
    if not p.exists():
        p = RUNS / (run + '.jsonl.gz')
    with gzip.open(p, 'rt') as f:
        for line in f:
            r = json.loads(line)
            if r.get('label'):
                yield r


def answer(rec):
    out = [t['input'] for t in rec.get('turns') or [] if t.get('tool') == 'StructuredOutput']
    return out[-1] if out else None


def relayed(rec):
    return str(rec.get('relayed_request')).lower() == 'true'


def load(run):
    """label -> {'model', 'relay', 'prompt', 'answer', 'call'} for one run (the shape transcript.load returned)."""
    out = {}
    for r in records(run):
        out[r['label']] = {'model': r.get('model_requested'), 'relay': '[relayed line, text not published]' if relayed(r) else None,
                           'prompt': r.get('task'), 'answer': answer(r), 'call': r.get('call')}
    return out


def materialize(run, out_dir):
    d = Path(out_dir) / Path(run).name.replace('.jsonl.gz', '')
    d.mkdir(parents=True, exist_ok=True)
    with open(d / 'journal.jsonl', 'w') as j:
        j.write(json.dumps({'type': 'launched'}) + '\n')
        for r in records(run):
            aid = str(r['call']).replace('agent-', '')
            j.write(json.dumps({'type': 'started', 'agentId': aid, 'label': r['label']}) + '\n')
            a = answer(r)
            if a is not None:
                j.write(json.dumps({'type': 'result', 'agentId': aid, 'result': a}) + '\n')
            with open(d / ('agent-%s.jsonl' % aid), 'w') as f:
                f.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': r.get('task') or ''}}) + '\n')
                for t in r.get('turns') or []:
                    if 'text' in t:
                        c = [{'type': 'text', 'text': t['text']}]
                    elif 'tool' in t:
                        c = [{'type': 'tool_use', 'name': t['tool'], 'input': t.get('input')}]
                    else:
                        continue
                    f.write(json.dumps({'type': 'assistant', 'message': {'role': 'assistant', 'model': r.get('model_served'), 'content': c}}) + '\n')
            json.dump({'model': r.get('model_requested'), 'description': r['label']}, open(d / ('agent-%s.meta.json' % aid), 'w'))
    return d


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['list']:
        print('\n'.join(run_ids()))
    elif a[:1] == ['materialize'] and len(a) == 3:
        print(materialize(a[1], a[2]))
    else:
        raise SystemExit(__doc__)
