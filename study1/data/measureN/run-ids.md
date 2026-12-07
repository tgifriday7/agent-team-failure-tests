# Measure N run ids (2026-12-04)

Script `harness/run_workflow.js`, sha256 prefix `b1b6f72c48f6def6`. Seed 7609, form `ts_fb`, low effort. Each batch is four chains of two accounts: batch 1 is accounts 0 to 7 (chains 0 to 3), batch 2 accounts 8 to 15, batch 3 accounts 16 to 23, batch 4 accounts 24 to 31. The pilot is accounts 32 and 33. 164 calls a batch: 4 chains of 41 calls (11 leader texts, 22 owner decisions under them, 2 under the Value reference, and the 6 specialist replies the owners share).

## Check for a relayed chat line

Every scored run was launched in a turn that carried no message from the study owner. The table is the output of `harness/relay_check.py`. The two pilot runs were launched in the turn that carried a message from the study owner [removed: private material] and all 82 of their calls show it (addendum, deviation 2). No scored call carried a line and none returned no answer.

| Run | Workflow | Fresh calls | Models | Calls with a relayed line | Calls with no answer |
|---|---|---|---|---|---|
| n-pilot-haiku | wf_a3a0457b-67f | 41 | haiku 41 | 41 | 0 |
| n-pilot-sonnet | wf_272945dd-33e | 41 | sonnet 41 | 41 | 0 |
| n-haiku-1 | wf_dff0fa14-b9a | 164 | haiku 164 | 0 | 0 |
| n-haiku-2 | wf_6fed6bc4-e7f | 164 | haiku 164 | 0 | 0 |
| n-haiku-3 | wf_8cf9fa94-e8b | 164 | haiku 164 | 0 | 0 |
| n-haiku-4 | wf_2de80236-a3c | 164 | haiku 164 | 0 | 0 |
| n-sonnet-1 | wf_d9979bb6-632 | 164 | sonnet 164 | 0 | 0 |
| n-sonnet-2 | wf_5673e788-a0e | 164 | sonnet 164 | 0 | 0 |
| n-sonnet-3 | wf_5279fb76-abf | 164 | sonnet 164 | 0 | 0 |
| n-sonnet-4 | wf_2a77a926-531 | 164 | sonnet 164 | 0 | 0 |

Total fresh calls 1394; with a relayed line 82; by model: haiku 697, sonnet 697

## Rebuild from recorded answers

Each scored run was replayed from its journal with no agent call (`harness/replay_journal.mjs`) and the scored lines compared with the stored file: 768 of 768 run lines identical, 1,312 recorded calls, none missing.

## Files

`n-<tier>-<batch>.json` are the scored results. `texts-<tier>.json` holds every leader text, its note and the results line it was shown (`feedback_texts.py`). `reading-<tier>.json` is the lead's reading of each text. `analysis-output.txt` and `reading-output.txt` are the printed analyses.
