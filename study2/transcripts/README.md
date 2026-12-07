# Transcripts

Every agent call in the 16 runs of study 2, extracted from the orchestration tool's session records. The record format is the same as study 1's (see `../../study1/transcripts/README.md`).

- `runs/<runId>.jsonl.gz`: one JSON record per agent call: `run`, `call`, `label`, `model_requested`, `model_served`, `date`, `relayed_request`, `task`, `turns`.
- `runs-manifest.jsonl`: one line per run: `runId`, `label`, `args`, `result` (the scored output lines), `agentCount`, `calls_published`, `models_served`, `dates`, `relayed` (calls that carried a relayed chat line), and `script_sha`.

Every run executed `study1/harness/run_workflow.js` unchanged (`script_sha` b1b6f72c48f6, also in `study1/transcripts/scripts/`).

Four runs were stopped by a container restart and resumed (see the deviation log in `../preregistration.md`). For those runs, only the calls that make up the final, scored result are published: for each distinct call, the last completed answer. Answers from the stopped pass that were replaced are not included. `calls_published` equals `agentCount` for every run.

The relayed chat line in study 2 was "Rerun here", in the 1,384 calls of the first four runs. Not included, as in study 1: the system prompt, skill listing and connector instructions the orchestration tool added to every call, and thinking blocks.
