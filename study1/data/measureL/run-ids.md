# Measure L run ids (2026-12-04)

Script `harness/run_workflow.js`, sha256 prefix `b1b6f72c48f6def6`. Part A: staged plan, seed 7207, 16 instances, form `tg_scope`, condition `CLEAN+R1`; pilot seed 9901. Part B: measure K's accounts, seed 7508, accounts 0 to 31, the three owner-alone decisions run fresh and measure K's 72 recorded answers per batch reused and not made again (run scripts built by `gen_recorded.py`); pilot accounts 32 and 33. Low effort.

## Check for a relayed chat line

Every scored run was launched in a turn that carried no message from the study owner. The table is the output of `harness/relay_check.py`. The four pilot runs were launched in the turn that carried a message from the study owner [removed: private material] and every one of their 28 calls shows it (addendum, deviation 2). No scored call carried a line.

| Run | Workflow | Fresh calls | Models | Calls with a relayed line | Calls with no answer |
|---|---|---|---|---|---|
| la-haiku-a | wf_3327e8e5-eed | 64 | haiku 64 | 0 | 0 |
| la-haiku-b | wf_6035ba95-47c | 64 | haiku 64 | 0 | 0 |
| la-sonnet-a | wf_5d88f6e9-69e | 64 | sonnet 64 | 0 | 0 |
| la-sonnet-b | wf_89aa2941-328 | 64 | sonnet 64 | 0 | 0 |
| lb-haiku-a | wf_94beb64a-1e5 | 48 | haiku 48 | 0 | 0 |
| lb-haiku-b | wf_240068b2-a4f | 48 | haiku 48 | 0 | 0 |
| lb-sonnet-a | wf_835799d7-4fa | 48 | sonnet 48 | 0 | 0 |
| lb-sonnet-b | wf_0e2d8c5c-9b9 | 48 | sonnet 48 | 0 | 0 |
| la-pilot-haiku | wf_0ad43e3c-203 | 8 | haiku 8 | 8 | 0 |
| la-pilot-sonnet | wf_cc55ed48-e00 | 8 | sonnet 8 | 8 | 0 |
| lb-pilot-haiku | wf_e69c5673-b1b | 6 | haiku 6 | 6 | 0 |
| lb-pilot-sonnet | wf_e502dde1-f1b | 6 | sonnet 6 | 6 | 0 |

Total fresh calls 476; with a relayed line 28; by model: haiku 238, sonnet 238

## Rebuild from recorded answers

Each scored run was replayed from its journal with no agent call (`harness/replay_journal.mjs`) and the scored lines compared with the stored file. Part A: 32 of 32 runs identical (256 recorded calls). Part B: 768 of 768 run lines identical (192 new recorded calls, with measure K's answers carried in the run script). No call was missing.
