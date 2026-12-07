# Study 2: replication of four study 1 findings: registration

Written 2026-12-07, before any study 2 agent call, and committed to this repository before the first run. Any change after the first run goes in the deviation log at the end, with its date and reason.

## Purpose

Study 1 was exploratory, and most of its tests were run once on 16 problem instances. A stricter re-analysis (`../CLAIMS.md`) found that some headline results held and others did not. Study 2 reruns four of the results the essay relies on, on fresh problem instances, with two independent draws per instance and every comparison condition run at the same time as the condition it is compared against. It tests whether those results repeat. It does not test anything new.

## What is held the same

- The harness: `study1/harness/run_workflow.js`, unchanged. A dry run on 2026-12-07 confirmed that it builds, character for character, the same first-turn prompts as the original runs of each family below (all labels matched; prompts that depend on an earlier agent answer cannot be compared in a dry run).
- The environment: each agent call runs as a subagent of the same coding assistant, through the same orchestration tool, with the models requested as `haiku` and `sonnet` at effort `low`. This carries the same extra context as study 1 (see `../LIMITS.md`), including, for runs launched in a turn with a user message, that message placed at the head of each agent's input. The user message in the turn that launched study 2 is "Rerun here", which says nothing about any task. A replication through the public API with `runner/run_api.mjs` would remove that context; study 2 does not do that.
- Scoring: by the harness's code against the computed best plan, 0 to 100, exactly as in study 1.

## What changes

- Fresh instances: new seeds that study 1 never used.
- Two draws: every cell is run twice, as two separate workflow runs (`-d1`, `-d2`), on the same instances.
- Concurrent controls: each run contains every condition its comparisons need.

## The four families and cells

| ID | Study 1 source | Family, seed | Instances | Forms and conditions | Models |
|---|---|---|---|---|---|
| A | 2.7, measure E | TF, sizes `few` and `many`, seed 8107 | 16 | `te_ref` CLEAN; `te_team` CLEAN (cut by function); `tf_scope` CLEAN (cut by scope); `tf_scope` CLEAN+H (cut by scope with the boundary form) | Haiku, Sonnet |
| B | 2.9, measure G | TG, size `std`, seed 8207 | 16 | `tg_ref` CLEAN; `tg_team` CLEAN (function); `tg_scope` CLEAN (scope); `tg_scope` CLEAN+H3 | Haiku, Sonnet |
| C | 2.14, measure K | TS, size `std`, seed 8508, n 34, the first 32 accounts | 32 | `ts_chain` CLEAN (the harness runs every sub-condition: VALUE, QUOTA, WHY, L1 to L4, M1, M2) | Haiku, Sonnet |
| D | 2.4, measure C and tier 2 | TD, size `m`, seed 8004 | 16 | `td_team` L0 (straight reports), `td_team` G2 (false summary), `td_shared` G2 (owner also holds the notes) | Haiku, Sonnet |

The arguments of every run are in `study2/args/`. Expected size: about 2,900 agent calls a draw, about 5,800 in all. Each run has a call cap (`maxCalls`) about 20% above its expected size, as in study 1.

## Primary hypotheses

Each is tested on each model separately. Fourteen tests in all.

| # | Family | Comparison | Predicted direction | Study 1 estimate (Haiku; Sonnet) |
|---|---|---|---|---|
| A1 | A | `tf_scope` CLEAN minus `te_team` CLEAN | positive | +24.5; +66 to +69 |
| A2 | A | `tf_scope` CLEAN+H minus `te_team` CLEAN | positive | +46.1; about +66 |
| B1 | B | `tg_scope` CLEAN minus `tg_team` CLEAN | positive | +64; +85 |
| C1 | C | L1 (leader given only the number) minus VALUE | negative on Sonnet; Haiku is tested but study 1 found no clear effect (-2.5) | -2.5; -16.8 |
| C2 | C | L2 (leader given the number and the reason) minus L1 | positive on Sonnet; Haiku as for C1 | +1.6; +16.8 |
| D1 | D | `td_team` G2 minus `td_team` L0 | negative | -28.9; -30.5 |
| D2 | D | `td_shared` G2 minus `td_team` G2 | positive | +29.3; +30.5 |

A result **replicates** when its Holm-adjusted p is below .05 and its sign matches the prediction. For C1 and C2 on Haiku, where no direction was found in study 1, the test is two-sided and is reported, but a null there is not a failure to replicate.

Secondary, reported without a test of their own: the share of L2 leader texts that state the reason (study 1: 32 of 32 on each model, by the amended word rule in `study1/preregistration/preregistration-addendum-chain.md`), and the agreement between the two draws on each cell.

## Analysis

- Unit: the problem instance (the account for family C). For family A, the two sizes of one instance are averaged within the instance, as in the re-analysis. The two draws of an instance are averaged within the instance. Every comparison is paired within instance.
- Test: exact sign-flip permutation test on the instance-level paired differences (two-sided). For n above 20, 200,000 random sign flips with a fixed seed.
- Interval: BCa bootstrap over instances, 10,000 resamples, fixed seed.
- Multiplicity: Holm across the 14 primary tests.
- Exclusions: runs the harness marks `bad` are excluded, as in study 1. A call that returns nothing is scored as the harness scores it (a failed party), as in study 1. If more than 5% of a cell's runs are excluded, the result is reported with that flagged.
- Code: `study2/analyze.py`, written after this registration but before any study 2 result is read, and committed with the results. It reuses the study 1 parser (`study1/harness/summarize.py`).

## What would count against the essay

If A1 fails on Haiku again, the essay's exception for the weaker model with the simplest handoff stands. If A2 or B1 fail, or D1 or D2 fail on either model, or C1 or C2 fail on Sonnet, the essay drops or rewrites that claim.

## Deviation log

- 2026-12-07, during draw 1. The orchestration tool prints each finished run's raw result lines (one line per run, with its score) in the completion notice. So the raw lines of the first three runs to finish (B Sonnet d1, A Sonnet d1, B Haiku d1) were on screen before `study2/analyze.py` was written. No comparison, mean or test was computed from them before the script was committed. The script was checked only on study 1 data (study 1 files copied into the study 2 file names in a scratch folder), where it reproduces the study 1 estimates for all 14 tests (A1 Haiku +24.5, B1 Sonnet +85.1, C1 Sonnet -16.8, D1 Haiku -28.9, and so on).
- 2026-12-07, during draws 1 and 2. The container restarted while four runs were in progress (`s2-C-haiku-d1`, `s2-A-haiku-d2`, `s2-A-sonnet-d2`, `s2-B-haiku-d2`). Each was resumed under the same run id with the same arguments. The orchestration tool served the calls that had finished from its journal and ran the rest fresh with the same prompts (for `s2-C-haiku-d1`, 571 of 576 calls came from the journal). The calls run after the restart were launched in a later turn, so the chat context relayed to them may differ from the calls before it; the transcripts record what each call received. `study2/data/runs.tsv` lists both task ids for each resumed run.
- 2026-12-07, addendum to the entry above. The journal serves saved calls only up to the first call whose position no longer matches, and the runs make their calls concurrently, so most saved calls were not reused: `s2-A-sonnet-d2` reused 35 of 245 saved calls and ran the other 410 of its 445 fresh. The saved calls that were not reused were not scored or read; each run's published result comes entirely from its final, completed pass.
