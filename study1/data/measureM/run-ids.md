# Measure M run ids (2026-12-04)

Script `harness/run_workflow.js`, sha256 prefix `b1b6f72c48f6def6`. Part A: the split-context pipeline of tier 2 (`TB`, size m, 6 stages, 5 options), 16 instances, three rounds, strict deciding step; a seat is moved to the other tier by its call label (`seats`). Pilot seed 9501. Part B: the team reports recorded in measures G and E on one tier, given to a fresh owner on the other (run scripts built by `gen_recorded.py`). Part C: measure K's leader texts recorded on one tier, given to owners on the other, accounts 0 to 31 of seed 7508. Low effort.

| Label | What it is |
|---|---|
| ma-allweak | Part A, every seat Haiku |
| ma-desk1, ma-desk2, ma-last | Part A, Sonnet at the named desk only, the deciding step on Haiku |
| ma-allstrong | Part A, every seat Sonnet, rerun without a relayed line |
| mb-tg-own*-team* | Part B, staged plan: the owner's tier and the tier whose team reports it reads |
| mb-tf-own*-team* | Part B, portfolio with few crossings |
| mc-own*-lead*-a, -b | Part C: the owner's tier and the tier whose leader text it reads; a is accounts 0 to 15, b is 16 to 31 |

## Check for a relayed chat line

Every scored run was launched in a turn that carried no message from the study owner. The table is the output of `harness/relay_check.py`. One of the two pilot runs was launched in the turn that carried a message from the study owner [removed: private material] and its 4 calls show it. No scored call carried a line. In the mixed cells the named seat ran on Sonnet and every other seat on Haiku, as the Models column shows.

| Run | Workflow | Fresh calls | Models | Calls with a relayed line | Calls with no answer |
|---|---|---|---|---|---|
| ma-allweak | wf_9e732721-8f3 | 76 | haiku 76 | 0 | 0 |
| ma-desk1 | wf_f85cc2eb-58d | 76 | haiku 57, sonnet 19 | 0 | 0 |
| ma-desk2 | wf_a2ebcdba-c30 | 76 | haiku 57, sonnet 19 | 0 | 0 |
| ma-last | wf_dd7cd391-1a6 | 76 | haiku 57, sonnet 19 | 0 | 0 |
| ma-allstrong | wf_47853500-4e7 | 156 | sonnet 156 | 0 | 0 |
| mb-tg-ownhaiku-teamsonnet | wf_8cb6ec9f-064 | 19 | haiku 19 | 0 | 0 |
| mb-tg-ownsonnet-teamhaiku | wf_8649b571-470 | 22 | sonnet 22 | 0 | 0 |
| mb-tf-ownhaiku-teamsonnet | wf_da2c48eb-3ee | 24 | haiku 24 | 0 | 0 |
| mb-tf-ownsonnet-teamhaiku | wf_f7cfa703-215 | 22 | sonnet 22 | 0 | 0 |
| mc-ownsonnet-leadhaiku-a | wf_90d59368-0c0 | 32 | sonnet 32 | 0 | 0 |
| mc-ownsonnet-leadhaiku-b | wf_3b02257f-ebb | 32 | sonnet 32 | 0 | 0 |
| mc-ownhaiku-leadsonnet-a | wf_514b5f8c-cb7 | 32 | haiku 32 | 0 | 0 |
| mc-ownhaiku-leadsonnet-b | wf_32b2392d-81a | 32 | haiku 32 | 0 | 0 |
| ma-pilot-desk1 | wf_180ad7c4-1e7 | 4 | haiku 3, sonnet 1 | 4 | 0 |
| ma-pilot-last | wf_444e6e44-69e | 4 | haiku 3, sonnet 1 | 0 | 0 |

Total fresh calls 683; with a relayed line 4; by model: haiku 360, sonnet 323

## Rebuild from recorded answers

Each scored run was replayed from its journal with no agent call and the scored lines compared with the stored file: part A 80 of 80 runs identical (460 recorded calls), part B 64 of 64 (87 new calls), part C 576 of 576 run lines (128 new calls). No call was missing.
