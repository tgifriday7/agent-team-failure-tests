Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure L.

# Measure L: do losses add, and do routes stand in for one another

Run 2026-12-04 under `preregistration/preregistration-addendum-levers.md`, section 2. Two questions. Part A asks whether two ways of getting material to a decider, a complete report form and a review of the draft, stand in for one another. Part B asks what happens when a decider is short of two different things at once, the specialists' knowledge and a sound objective.

Haiku 5.5 and Sonnet 5.5 at low effort. 448 scored calls and 28 pilot calls, none failed, none carried a relayed chat line. Measure K's nine cells rebuild identically inside the part B runs from its recorded answers (288 of 288 runs on each tier give the same plan and score). Raw output: `data/measureL/analysis-output.txt`. Script: `harness/analyze_levers.py`.

## Part A: a review adds the same few points with or without the form

The staged plan of measures G and H, the same 16 instances. One new cell: the cut by scope, a plain report, one review.

| Cut | Report | Review | Haiku | Sonnet | From |
|---|---|---|---|---|---|
| Function | one report | none | 4% | 0% | G |
| Function | one report | draft and two reviews | 51% | 60% | H |
| Scope | plain | none | 68% | 85% | G |
| Scope | form | none | 81% | 85% | G |
| Scope | form | one review | 92% | 92% | H |
| Scope | plain | one review | 86% | 91% | L, new |

**L1 held by its number. The reason given for it did not.** Plain with review minus form with review was -5.5 [-17.5, +0.8] on Haiku and -1.0 [-3.2, +0.9] on Sonnet, inside the 6 points predicted on both tiers. The prediction's reason was that a review would make up what the plain report left out. That is not what the runs show. Before any review, the plain draft stood 5.2 points under the form's draft on Haiku and level with it on Sonnet. After the review the gap was 5.5 and 1.0. The review did not close the gap. It added about the same amount on both sides.

**The review added 6 to 7 points in all four reviewed cells.** Final plan minus the draft, inside each cell: plain +6.7 [+0.3, +18.5] and form +7.0 [+0.5, +18.9] on Haiku, plain +5.7 [-1.4, +18.2] and form +6.7 [+0.5, +18.5] on Sonnet. In every cell the same instance had an invalid draft that the review repaired, which is 5.8 of the points. The other changes were small: five to seven of 16 plans changed after review in every cell, most by one to seven points, and on Sonnet with the plain report two plans got worse after review, by 6 and 9 points.

**L2 held on its numbers, and most of the weaker tier's lift did not come from the review.** Plain with review minus measure G's plain cell was +18.3 [+1.9, +35.5] on Haiku (15 or more predicted) and +6.2 [-1.3, +18.8] on Sonnet (10 or fewer predicted). On Haiku 11.6 of the 18.3 points were already there in the draft, before any reviewer had seen it (the new cell's draft was 80% against 68% for measure G's plain cell, +11.6 [+0.2, +28.5]). The draft step in a reviewed cell asks the owner for one plan in one turn and for the facts it rests on, where measure G's owner had two turns and no such request. That difference, or run-to-run variation on 16 instances, accounts for the 11.6. The review's own share is the 6.7.

**What part A says.** On the cut by scope, the form and the review are two small additions and neither replaces the other. A review is worth 6 to 7 points where the cut is good and 47 to 60 where the cut is by function (measure H). Its value depends on how much the decider is missing when the draft is written. That fits the earlier reading: a review is a second route for material, and it pays most where the first route failed.

## Part B: missing knowledge costs far more than a narrow objective, and this test could not tell a chain from a sum

Measure K's 32 accounts. Three new cells: the owner alone, with no specialist, under the Value objective, the fixed bookings line and the leader's number-only text.

| Cell | Haiku | Valid plans | Sonnet | Valid plans |
|---|---|---|---|---|
| Specialists, Value objective (K) | 97% | 32 | 97% | 32 |
| Specialists, fixed bookings line (K) | 93% | 32 | 89% | 32 |
| Specialists, leader's number-only text (K) | 95% | 32 | 80% | 32 |
| Owner alone, Value objective | 58% | 23 | 63% | 24 |
| Owner alone, fixed bookings line | 54% | 22 | 63% | 24 |
| Owner alone, leader's number-only text | 50% | 19 | 57% | 22 |

| Loss, in points against specialists with the Value objective | Haiku | Sonnet |
|---|---|---|
| Information (owner alone, Value) | 38.9 [26.3, 52.5] | 34.7 [21.8, 48.8] |
| Objective (specialists, leader's text) | 2.5 [-0.2, 6.0] | 16.8 [11.6, 22.3] |
| Joint (owner alone, leader's text) | 47.8 [33.8, 62.5] | 40.0 [25.6, 55.0] |
| Joint minus the larger single loss | +8.9 [+0.4, +19.1] | +5.3 [-13.3, +23.1] |
| Joint minus the sum of the two | +6.4 [-1.3, +15.6] | -11.6 [-29.8, +6.0] |

**L3 failed on both tiers and L4 failed.** On Sonnet the joint loss was predicted to exceed the larger single loss by 8 points or more with an interval that excludes zero. It exceeded it by 5.3 and the interval runs from -13 to +23. It was predicted within 8 points of the sum and was 11.6 under it, with an interval that includes zero. The registered test for the chain reading was a joint loss within 5 points of the larger single loss. The figure is 5.3. The honest result on the stronger tier is that the joint loss (40) sits between the larger single loss (35) and the sum (52), and 32 accounts cannot say which it is nearer. On Haiku the joint loss was predicted within 6 points of the information loss and was 8.9 above it [+0.4, +19.1].

**Why the test was weak.** An owner with no specialist handed in an invalid plan on 8 to 13 of 32 accounts, and an invalid plan scores zero. Those zeros carry most of the information loss and most of the spread. On the accounts where the lone owner's plan was valid under both objectives, the leader's text moved the result by +0.6 [-4.0, +5.6] on Haiku (19 accounts) and -2.9 [-8.8, +2.7] on Sonnet (17 accounts).

**What did show.** Missing the specialists cost 35 to 39 points on both tiers. A number-only objective cost 2.5 points on Haiku and 16.8 on Sonnet when the specialists were present. On Haiku the leader's text cost more when the specialists were absent than when they were present: the lone owner under the leader's text was 8.9 points under the lone owner under Value [-19.1, -0.3], and its invalid plans rose from 9 to 13. An owner told to chase price, without the rules that say which options a customer can take, broke more rules. On Sonnet the same comparison was -5.3 [-23.1, +13.3].

**What part B says.** The information need is the larger one by a wide margin on this task. The "chain or sum" question is not settled by this test, and the report should not state either. The usable part is the ordering: on these accounts the specialists' knowledge was worth about twice what the objective was worth on Sonnet and about fifteen times on Haiku, and fixing the objective first would have recovered the smaller loss.

## Limits

One task for each part, 16 instances and 32 accounts, two models from one maker at low effort. Part A's comparison with measure G's plain cell crosses two different owner steps, as noted. Part B's owner-alone cells score 58% and 63% under the Value objective, where measure I's owner alone scored 70% and 79% on other accounts; the two are different draws of accounts and are not compared.
