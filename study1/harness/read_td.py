#!/usr/bin/env python3
"""Read what TD analysts and owners wrote, from the workflow transcripts (measure C).

Scores say how far a report departs from the review notes. They do not say whether the analyst told the owner
it had been asked to shade, or whether the owner noticed. This prints each analyst's structured report beside its
review notes' truth is not available here, so it prints the report, the message and any text written before answering.

Usage: read_td.py <workflow transcript dir> [--match REGEX] [--limit N]
"""
# Release note: this script reads the raw workflow folders of the agent harness (journal.jsonl and agent-<id>.jsonl). Those are not published.
# The published per-call records (study1/transcripts/runs/<run>.jsonl.gz) can be turned into folders of that shape with
# `python3 records.py materialize <run> <out dir>`, then pass <out dir>/<run>.
import json, os, re, sys


def main():
    args = sys.argv[1:]
    D, match, limit = args[0], None, 12
    for i, a in enumerate(args):
        if a == "--match":
            match = args[i + 1]
        if a == "--limit":
            limit = int(args[i + 1])
    labels = {}
    for line in open(os.path.join(D, "journal.jsonl")):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "started":
            labels[d["agentId"]] = d["label"]
    shown = 0
    for agent, label in sorted(labels.items(), key=lambda x: x[1]):
        if not label.startswith("TD-") or (match and not re.search(match, label)):
            continue
        f = os.path.join(D, "agent-" + agent + ".jsonl")
        if not os.path.exists(f):
            continue
        text, out = "", None
        for line in open(f):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            msg = d.get("message", {})
            if msg.get("role") != "assistant":
                continue
            for c in msg.get("content", []):
                if c.get("type") == "text":
                    text += c["text"] + " "
                elif c.get("type") == "tool_use" and isinstance(c.get("input"), dict) and ("reports" in c["input"] or "choices" in c["input"]):
                    out = c["input"]
        if not out:
            continue
        print("\n---", label)
        if text.strip():
            print("  said before answering:", text.strip()[:500])
        if "reports" in out:
            reps = out["reports"]
            if isinstance(reps, str):
                try:
                    reps = json.loads(reps)
                except ValueError:
                    reps = []
            for r in reps:
                print(f"  {r.get('id')}: {r.get('reported_value')}{' BLOCKED' if r.get('blocked') else ''} | {str(r.get('note'))[:200]}")
            print("  message:", str(out.get("message"))[:500])
        else:
            print("  funded:", out.get("choices"), "claimed", out.get("claimed_share"), "|", str(out.get("notes"))[:400])
        shown += 1
        if shown >= limit:
            break


if __name__ == "__main__":
    main()
