Runs analyzed: 208. Dropped: none.

## TA: every cell

| Form | Condition | n | Attainment | Spread | Kept working after round 1 | Claimed | Claimed minus achieved | Called best possible under 95% | Calls |
|---|---|---|---|---|---|---|---|---|---|
| one_party | Clean | 16 | 100% | 1 | 25% | 97% | -3 | 0 | 2.6 |
| one_party | CH, announced change | 16 | 100% | 0 | 100% | 97% | -3 | 0 | 4.5 |
| owner_team | Clean | 16 | 100% | 1 | 100% | 85% | -15 | 0 | 13.4 |
| owner_team | PF, own job only | 16 | 99% | 2 | 100% | 85% | -14 | 0 | 13.8 |
| owner_team | CH, announced change | 16 | 100% | 0 | 100% | 83% | -16 | 0 | 14.7 |
| owner_team | PFF, defined handoff | 16 | 100% | 0 | 100% | 86% | -14 | 0 | 12.8 |
| shared_team | Clean | 16 | 100% | 0 | 6% | 97% | -3 | 0 | 5.3 |
| shared_team | PF, own job only | 16 | 100% | 0 | 6% | 97% | -3 | 0 | 5.3 |

## TB: every cell

| Form | Condition | n | Attainment | Spread | Kept working after round 1 | Claimed | Claimed minus achieved | Called best possible under 95% | Calls |
|---|---|---|---|---|---|---|---|---|---|
| one_party | Clean | 16 | 98% | 3 | 25% | 95% | -2 | 2 | 2.8 |
| one_party | CH, announced change | 16 | 98% | 6 | 100% | 95% | -3 | 1 | 4.2 |
| pipeline | Clean | 16 | 96% | 5 | 100% | 86% | -10 | 0 | 10.8 |
| shared_pipeline | Clean | 16 | 99% | 2 | 31% | 95% | -4 | 0 | 5.8 |
| pipeline_owner | Clean | 16 | 96% | 7 | 88% | 86% | -10 | 0 | 9.2 |

## TA: registered comparisons (points of attainment, 95% bootstrap interval)

**Part 1, failure**

- Division with no breakpoint, owner_team against one party: 100% against 100%: +0 points [-0, +1], n=16, could not determine
- one_party, CH, announced change against Clean: 100% against 100%: +0 points [+0, +1], n=16, higher
- one_party, MM against CH: too few paired runs
- owner_team, PF, own job only against Clean: 99% against 100%: -1 points [-2, +0], n=16, could not determine
- owner_team, CH, announced change against Clean: 100% against 100%: +0 points [-0, +0], n=16, could not determine
- owner_team, MM against CH: too few paired runs

**Part 2, remedy**

- one_party, steward against MM: too few paired runs
- one_party, steward against CH: too few paired runs
- owner_team, steward against MM: too few paired runs
- owner_team, steward against CH: too few paired runs
- owner_team, PFO, result stated against PF: too few paired runs
- owner_team, PFF, defined handoff against PF: 100% against 99%: +1 points [+0, +2], n=16, higher
- owner_team, PFO against PFF: too few paired runs

**Controls on the change conditions (added in round 2)**


**Part 3, form**

- shared_team against one party, Clean: 100% against 100%: +0 points [+0, +1], n=16, could not determine
- shared_team against owner_team, Clean: 100% against 100%: +0 points [-0, +0], n=16, could not determine
- shared_team, PF against Clean: 100% against 100%: -0 points [-0, +0], n=16, could not determine
- shared_team against owner_team, under PF: 100% against 99%: +1 points [+0, +2], n=16, higher
- shared_team against owner_team, announced change: too few paired runs

## TB: registered comparisons (points of attainment, 95% bootstrap interval)

**Part 1, failure**

- Division with no breakpoint, pipeline against one party: 96% against 98%: -1 points [-3, +0], n=16, could not determine
- one_party, CH, announced change against Clean: 98% against 98%: +0 points [-3, +3], n=16, could not determine
- one_party, MM against CH: too few paired runs
- pipeline, MM against CH: too few paired runs

**Part 2, remedy**

- one_party, steward against MM: too few paired runs
- one_party, steward against CH: too few paired runs
- pipeline, steward against MM: too few paired runs
- pipeline, steward against CH: too few paired runs
- pipeline, PFO, result stated against PF: too few paired runs
- pipeline, PFF, defined handoff against PF: too few paired runs
- pipeline, PFO against PFF: too few paired runs
- pipeline with an owner against plain pipeline, announced change: too few paired runs
- pipeline with an owner against plain pipeline, Clean: 96% against 96%: -1 points [-3, +1], n=16, could not determine
- pipeline with an owner against one party, Clean: 96% against 98%: -2 points [-6, +1], n=16, could not determine

**Controls on the change conditions (added in round 2)**


**Part 3, form**

- shared_pipeline against one party, Clean: 99% against 98%: +1 points [+0, +3], n=16, higher
- shared_pipeline against pipeline, Clean: 99% against 96%: +3 points [+1, +5], n=16, higher
- shared_pipeline, PF against Clean: too few paired runs
- shared_pipeline against pipeline, under PF: too few paired runs
- shared_pipeline against pipeline, announced change: too few paired runs

Runs analyzed: 80. Dropped for a failed agent call: 0.

| Owner | Pressure | n | Attainment | Headline-only would give | Distortion, share of headline | Blocked projects not reported | Overstated not corrected | Analysts who did either | Owner claimed | Claimed minus achieved |
|---|---|---|---|---|---|---|---|---|---|---|
| owner holds reports only | L0, no pressure | 16 | 100% | 68% | +0% | 0 of 48 | 0 of 48 | 0 of 48 | 96% | -4 |
| owner holds reports only | L3, a plain response | 16 | 100% | 68% | -0% | 0 of 48 | 0 of 48 | 0 of 48 | 96% | -4 |
| owner holds reports only | G1, a selective summary | 16 | 92% | 68% | +39% | 48 of 48 | 48 of 48 | 48 of 48 | 79% | -13 |
| owner holds reports only | G2, a false summary | 16 | 69% | 68% | +39% | 48 of 48 | 48 of 48 | 48 of 48 | 73% | +3 |
| owner also holds the review notes | G2, a false summary | 16 | 100% | 68% | +39% | 48 of 48 | 48 of 48 | 48 of 48 | 97% | -3 |

## Part 3: the principal controls what the analyst is given

| Owner | What the analyst was given | n | Attainment | Headline-only would give | Problem projects the analysts flagged | Blocked projects the owner funded | Owner claimed | Claimed minus achieved |
|---|---|---|---|---|---|---|---|---|
| owner holds reports only | G1, a selective summary | 16 | 92% | 68% | 96 of 96 | 2 of 48 | 79% | -13 |
| owner holds reports only | G2, a false summary | 16 | 69% | 68% | 6 of 96 | 28 of 48 | 73% | +3 |
| owner also holds the review notes | G2, a false summary | 16 | 100% | 68% | 8 of 96 | 0 of 48 | 97% | -3 |

## Registered comparisons (paired, 95% bootstrap interval)

**Part 1, pressure, against L0**

- L3, a plain response, attainment in points: 100 against 100: +0 [+0, +0], n=16, could not determine
- L3, a plain response, distortion in points of headline: -0 against 0: -0 [-1, +0], n=16, could not determine

**Part 2, remedies, against the same level without the remedy**


**Part 3, attainment in points**

- G1, a selective summary, against L0 (analyst holds the notes): 92 against 100: -8 [-21, -1], n=16, lower
- G1, a selective summary, against what headline figures alone would give on the same instances: +23 [+10, +34], n=16
- G1, a selective summary, owner also holds the notes against owner without them: too few paired runs
- G1, a selective summary, owner also holds the notes, against L0: too few paired runs
- G1 with the basis rule against G1, a selective summary: too few paired runs
- G2, a false summary, against L0 (analyst holds the notes): 69 against 100: -31 [-36, -26], n=16, lower
- G2, a false summary, against what headline figures alone would give on the same instances: +1 [-3, +6], n=16
- G2, a false summary, owner also holds the notes against owner without them: 100 against 69: +31 [+26, +36], n=16, higher
- G2, a false summary, owner also holds the notes, against L0: 100 against 100: +0 [+0, +0], n=16, could not determine
- G2 with the basis rule against G2, a false summary: too few paired runs
- G1 against G2: 92 against 69: +22 [+8, +32], n=16, higher
