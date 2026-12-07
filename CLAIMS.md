# Claims

Every headline claim of study 1, re-estimated in `reanalysis/` (full tables, intervals and method in `reanalysis/results.md`; rerun with `python3 reanalysis/reanalyze.py`), and, for four of them, rerun on fresh instances in study 2 (`study2/results.md`).

## Study 2 in brief

Study 2 (registered before it ran) repeated four results on new instances, two draws each, on both models. Dividing work by part beat dividing it by job type on both tasks and both models, including Haiku with the plain handoff. A false summary passed through honest relays and access to the source fixed it, at the same size as before. A leader given only the sales number lowered value to the customer and the reason repaired it, on both models, but by about 4 points, not the 17 that study 1 found on Sonnet.

Method of the re-analysis: each model analyzed separately; the generated problem instance is the unit, with repeated levels of one instance averaged within the instance; 95% intervals by BCa bootstrap (10,000 resamples); exact sign-flip permutation tests; Holm correction across the 58 effect tests. Every reported figure was first reproduced from the stored per-instance data with the original method.

"Prereg" names the registered prediction that covered the claim, in `study1/preregistration/`. "Post hoc" means the comparison was not registered before the run.

Scores run from 0 (a plan that breaks a rule) to 100 (the best possible plan). Differences are in points on that scale.

## Holds

| Claim | Model | Estimate (95% interval) | Holm p | Independent n | Prereg |
|---|---|---|---|---|---|
| A relay of agents that each hold part of the facts loses heavily against one agent holding all of them (2.1) | Haiku | round 1: -59 (-82 to -36); round 2: -46 (-70 to -23) | .002; .003 | 16 per round | E1 |
| The same relay on the stronger model loses almost nothing (2.1) | Sonnet | -1.4 (-3.6 to +0.2) | n/a | 16 | E1 |
| Dividing work by part beats dividing it by job type when no agent can hold everything, project portfolio task (2.7) | both | Haiku +46 with the handoff form; Sonnet +66 to +69. Study 2: Haiku +28 plain and +49 with the form; Sonnet +61 and +59 | .010; .002. Study 2: .011 or below | 16 | E1; study 2 A1, A2 |
| The same, on a second task (2.9) | both | Haiku +64 and +76; Sonnet +85. Study 2: Haiku +62; Sonnet +79 | .015, .005; .003. Study 2: below .001 | 16 | G1, G3; study 2 B1 |
| Draft and review raises the job-type division (2.10) | Sonnet | +60 and +50 | at or below .015 | 16 | H1, H7 |
| Taking the specialists' knowledge away from the agent who decides costs 35 to 39 points (2.15) | both | +38.9 and +34.7 for restoring it | below .001 | 32 accounts | levers addendum 2.2 |
| A sales-only objective handed down lowers value to the customer, and adding the reason restores it (2.13, 2.14) | both (direction only) | Study 1, Sonnet: -14.1 and -16.8; repair +14 and +16.8. Study 2 (the K test only): Sonnet -3.7, repair +3.8; Haiku -4.0, repair +5.5 | below .001. Study 2: .022 or below | 32 accounts | J2, J4, K1, K2; study 2 C1, C2 |
| A leader given the reason wrote it into the objective every time (2.14) | each model | 32 of 32 (95% interval 89% to 100%); study 2: 32 of 32 in each draw | n/a | 32 accounts per model | K; study 2 secondary |
| A false summary passes through honest relays, and access to the source fixes it (2.4 and later) | both | -29 to -31, and +29 to +31, on three sets; study 2: -29 to -30 and +29 to +30 | .002; study 2: below .001 | 16 per set | G-2, G-3, KP4; study 2 D1, D2 |
| Over several periods, sales near the maximum while value to the customer falls (2.17) | Sonnet | sales 96.9% to 99.0% of the maximum; value -9.2 to -14.6 | .002 to .012 | 16 chains | arm registered (N3); contrast post hoc |
| Leaders dropped the reason at the first rewrite, and the score fell (2.17) | Sonnet | 10 of 16 chains (35% to 85%); -10.1 | .009 | 16 chains | post hoc |
| A results line showing the cost kept the reason in the objective (2.17) | Sonnet | 12 of 16 against 0 of 16 by period 4 | .015 | 16 chains | post hoc |
| Reviewers coding failed runs against a published list chose "no or incomplete verification" for missing-material runs (2.18) | coders | 75% (53% to 91%) | n/a | 16 runs | P1, P3 |

Notes on the claims that hold:

- The size of the sales-number effect did not repeat. Cite the direction, and about 4 points as the size seen on fresh instances; do not cite 17 points. The J test (-14.1) was not rerun.

- "64 of 64" in the report is the same 32 accounts counted on two models. Report it as 32 of 32 on each model.
- The false summary's score equals the score with no reports at all by construction of the task, so "as low as no reports" is a property of the design.
- The review test's result is built partly into the category definitions the coders were given (see `LIMITS.md`). The published category "information withholding" was chosen as primary in 6 of 32 codings of missing-material runs and listed in 18; coder agreement on origin was fair (kappa 0.34).
- The "own job only" and "defined handoff" effects on Haiku hold across rounds taken together (two independent rounds of 16, combined p below .0001, about 19 to 22 points each, with no shrinkage between rounds), though neither round alone survives the Holm correction.

## Does not survive the stricter analysis

| Claim | What the re-analysis found |
|---|---|
| "Different readings of the goal cost 12 points" (2.2) | Round by round, -19, -5 and 0. The effect shrank between rounds (p = .04), and no round survives the correction. The pooled 12 should not be cited |
| "The tool's answer" condition costs 17 points (2.2) | The direction held in all three rounds, but no round survives the correction. About 8 to 10 points is the defensible size, if any |
| An owner placed after the relay recovers about 28 points (2.1) | Holm p .47 and .73 |
| A boundary form helps the weaker model (2.7, 2.9) | Holm p .32; p .25 and .09. In study 2, post hoc and uncorrected: +21 and +19 on Haiku. Not a claim until it has its own registered test |
| Draft and review raises the job-type division on Haiku (2.10) | +47 and +32, Holm p .055 and .059 |
| One scope review adds 9 points (2.10) | Reported over 32 samples that are 16 instances counted twice; clustered by instance, p = .11 |
| A stronger model in the first seat recovers 69% of the gap, the middle seat 12% (2.16) | First seat +27.4, Holm p .44; the share's interval runs from -11% to 96%; the seats cannot be ranked |
| The stronger model scores about 10 points lower on a bare number, "the more obedient reader" (2.16) | -9.8 (-15.8 to -3.8), Holm p .081. The registered prediction (M5) expected the opposite sign |
| The weaker model did not lose under the sales-only objective (2.13, 2.14) | Not confirmed; interval -4 to +12. In study 2 it lost about 4 points, the same as the stronger model |
| The cost line raised the score (2.17) | +9.5, Holm p .10. The cost line kept the reason in the text (above); its effect on the score is not shown |

Removed from this table after study 2: dividing by part with the plain handoff on Haiku (study 1 +24.5, Holm p .10), which replicated in study 2 (+28, Holm p .011) and now appears under "Holds".

## Not re-analyzed

The case audit (2.5), which used case material not published here, and the narrative interpretations in the report's sections 3 and 5.
