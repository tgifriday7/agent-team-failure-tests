# Measure P run ids (2026-12-04)

Script `harness/measureP/run_measureP.js`, sha256 prefix `6c0bb3b647086d77`. Selection by `select_p.py`, draw seed 7710, stored in `selection.json`. 54 runs, two views, two coders, low effort. The pilot coded three runs that the draw did not take.

## Check for a relayed chat line

Every coder run was launched in a turn that carried no message from the study owner. The table is the output of `harness/relay_check.py`. No call carried a line and none returned no answer.

| Run | Workflow | Fresh calls | Models | Calls with a relayed line | Calls with no answer |
|---|---|---|---|---|---|
| p-pilot | wf_0fab19f8-5b0 | 12 | haiku 6, sonnet 6 | 0 | 0 |
| p-full-haiku | wf_716c845e-8a7 | 54 | haiku 54 | 0 | 0 |
| p-full-sonnet | wf_c2c99b34-db8 | 54 | sonnet 54 | 0 | 0 |
| p-decider-haiku | wf_2b30e977-94a | 54 | haiku 54 | 0 | 0 |
| p-decider-sonnet | wf_453863d2-c90 | 54 | sonnet 54 | 0 | 0 |

Total fresh calls 228; with a relayed line 0; by model: haiku 114, sonnet 114
