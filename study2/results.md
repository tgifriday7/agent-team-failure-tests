# Study 2: results

Study 2 reran four study 1 results on fresh problem instances, two independent draws per instance, with every comparison condition run at the same time as the condition it is compared against. The registration is `preregistration.md`, committed before the first run; its deviation log lists what happened during the runs. The analysis is `analyze.py`, committed before it was run on study 2 data; `results.json` is its output.

16 workflow runs, 5,854 agent calls, 2026-12-07. No call failed and no run was excluded. Served models: `claude-haiku-5-5` and `claude-sonnet-5-5`.

Scores run from 0 (a plan that breaks a rule) to 100 (the best possible plan). Differences are in points. Unit: the problem instance (the account for family C), with sizes and draws averaged within the instance. Intervals: BCa bootstrap, 10,000 resamples. p: two-sided sign-flip permutation test. Holm across the 14 tests.

## Primary tests

| Test | Comparison | Model | Study 1 | Study 2 (95% interval) | n | Holm p | Result |
|---|---|---|---|---|---|---|---|
| A1 | Divide by part, plain handoff, minus divide by job type (portfolio task) | Haiku | +24.5 | +28.1 (+12.5 to +44.6) | 16 | .011 | replicates |
| A1 | | Sonnet | +66 to +69 | +61.4 (+54.9 to +69.0) | 16 | <.001 | replicates |
| A2 | Divide by part with the boundary form, minus divide by job type | Haiku | +46.1 | +49.2 (+35.9 to +60.0) | 16 | <.001 | replicates |
| A2 | | Sonnet | about +66 | +59.3 (+48.5 to +68.1) | 16 | <.001 | replicates |
| B1 | Divide by part minus divide by job type (staged-plan task) | Haiku | +64 | +61.5 (+41.7 to +76.3) | 16 | <.001 | replicates |
| B1 | | Sonnet | +85 | +78.7 (+66.9 to +86.9) | 16 | <.001 | replicates |
| C1 | Leader given only the sales number, minus the value objective | Haiku | -2.5 | -4.0 (-6.6 to -0.3) | 32 | .022 | effect found (two-sided; not predicted) |
| C1 | | Sonnet | -16.8 | -3.7 (-6.0 to -2.0) | 32 | .001 | replicates in sign; about a fifth of the study 1 size |
| C2 | Leader given the number and the reason, minus number only | Haiku | +1.6 | +5.5 (+3.0 to +8.2) | 32 | .001 | effect found (two-sided; not predicted) |
| C2 | | Sonnet | +16.8 | +3.8 (+2.0 to +6.2) | 32 | .001 | replicates in sign; about a fifth of the study 1 size |
| D1 | False summary minus straight reports | Haiku | -28.9 | -29.6 (-37.3 to -22.2) | 16 | <.001 | replicates |
| D1 | | Sonnet | -30.5 | -29.3 (-36.2 to -23.3) | 16 | <.001 | replicates |
| D2 | Owner also holds the notes, minus owner without, under the false summary | Haiku | +29.3 | +29.6 (+22.2 to +37.3) | 16 | <.001 | replicates |
| D2 | | Sonnet | +30.5 | +29.3 (+23.3 to +36.3) | 16 | <.001 | replicates |

All 12 directional tests met the registered rule (Holm p below .05, sign as predicted). The two Haiku tests in family C, registered as two-sided with no prediction, both found an effect in the same direction as on Sonnet.

## What this changes

- **Dividing work by part instead of by job type** (A, B) repeated on both models and both tasks at close to the study 1 sizes. The Haiku plain-handoff result, which did not survive the study 1 re-analysis (Holm p .10 over 58 tests), held here (+28, Holm p .011 over 14 tests; unadjusted p .006). By the registration's rule, the essay's exception for that case no longer applies.
- **The sales number without its reason** (C) repeated in direction on both models, and the reason repaired it on both. The size did not repeat. On Sonnet the loss was about 4 points against 16.8 in study 1, and the repair about 4 against 16.8. Haiku, where study 1 found no clear effect, showed the same small effect as Sonnet. The study 1 figure of about 17 points on Sonnet should not be cited as the size of the effect. Study 2 did not rerun the related study 1 test J (-14.1); its size is unconfirmed.
- **A false summary passing through honest relays** (D) repeated almost exactly. As in study 1, the false summary's score equals the score with no reports at all by construction of the task, so the size is set by the design. What repeated is that the relays passed it on and that access to the source fixed it.

## Secondary

- Leaders given the reason wrote it into the objective in 32 of 32 accounts on each model in each draw (amended word rule, as in study 1).
- Agreement between draws. The two draws gave close estimates for every test (A1 Haiku +25.3 and +31.0; C1 Sonnet -2.5 and -4.9; the others within 11 points of each other). At the level of a single instance, agreement was weaker: for many cells the correlation between draws was below .5, and for the divided-team cells on the portfolio task a single instance's score moved by 11 to 23 points on average from one draw to the other. The effects are averages; one instance's result, read alone, is unreliable.

## Post hoc, not registered

The boundary form against the plain handoff, both dividing by part: Haiku +21.1 (+11.6 to +33.3) on the portfolio task and +19.4 (+8.1 to +36.9) on the staged-plan task; Sonnet -2.1 and +5.4. This was not one of the 14 tests and is not corrected for multiplicity. It suggests the study 1 finding that the form helps the weaker model, which did not survive the re-analysis, may be real; it would need its own registered test.

## Context the agents received

As in study 1, each call ran as a subagent of the coding assistant and received its context (see `../LIMITS.md`). The first four runs (draw 1 of families A and B) were launched in the turn whose user message was "Rerun here", and each of their 1,384 calls carried that line at the head of its input. Calls launched in later turns carried no relayed line. Within every run, all conditions received the same context, so each comparison is unaffected; the estimates from draw 1 and draw 2 of families A and B are close (above).

## Files

- `args/`: the arguments of each run.
- `data/<label>.json`: each run's scored result lines, as the harness returned them, plus its run id. `data/runs.tsv` maps labels to run ids.
- `results.json`: the analysis output.
- `transcripts/`: every agent call, in the format of `../study1/transcripts/`.
