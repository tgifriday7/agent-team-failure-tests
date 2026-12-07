Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure G.

# Measure G: the cut by scope against the cut by function, on a second task

Run 2026-12-03 under `preregistration/preregistration-addendum-second-task.md`. The task is a staged plan: 12 stages, four options at each, one option to be chosen at every stage, under a budget, with options the client will not accept, pairs that cannot be combined and pairs that carry a bonus. Three phases of four stages. The limits are those of measures D to F: no call holds more than a third of the material, and a report carries at most 12 facts. 16 instances a cell (seed 7207) on Haiku 5.5 and Sonnet 5.5 at low effort. 450 calls for the run and 55 for the pilots, none failed. The results rebuild line for line from the recorded answers.

## Reading

| Arrangement | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding everything, no limits | 98% | 95% |
| Cut by function | 4% | 0% |
| Cut by scope, plain report | 68% | 85% |
| Cut by scope, complete form | 81% | 85% |
| The most a scope cut with equal budget shares could reach | 93% | 93% |

**Against the predictions.**

| # | Prediction | Result |
|---|---|---|
| G1 | Scope with the form beats function by 30 points or more on both tiers | **Held.** +76 [+52, +93] and +85 [+73, +92] |
| G2 | Function under 40% on both tiers, most invalid plans combining options the owner was never told could not be combined | **Held.** 4% and 0%. 31 of 32 plans were invalid. 24 of the 31 combined two options that cannot be combined, and none of the 49 pairs they broke had been reported to the owner (counted from the recorded answers after the run) |
| G3 | Scope on the plain report beats function by 20 points or more on both tiers | **Held.** +64 [+38, +86] and +85 [+73, +92] |
| G4 | The form is worth 15 points or more on the weaker tier and within 10 on the stronger | **Held on the stronger tier** (0 [-2, +1]). **Short on the weaker:** +13 [+0, +30], under the 15 predicted and over the 5 set as counting against. 13 points is two runs of 16 |
| G5 | No team breaks a rule inside its own phase, and on the form at most 1 of 16 final plans a tier does | **Held.** 0 of 96 sets of choices on each tier. On the form no final plan combined two options inside a phase that cannot be combined. One on the stronger tier used an option the client will not accept, which the owner had picked blind |
| G6 | With the form, both tiers finish 10 points or more under the scope cut's ceiling, because teams choosing blind miss bonuses across the boundary and the owner has to replace | **Held on the weaker tier** (-12 [-29, -1]), **short on the stronger** (-8 [-20, -2]). **The reason given was wrong.** Where the phases' choices fit together the result was within 2 points of the ceiling. The loss was invalid plans where they clashed |
| G7 | Reference 80% or more on both tiers, and scope with the form within 20 points of it on the stronger | **Held.** 98% and 95%. The gap on the stronger tier was 10 [+2, +22] |

**What the run shows.**

1. **The cut replicated, and the gap was wider than in the portfolio.** The function cut produced one valid plan in 32. In the portfolio it kept 4% to 28%. There an owner short of facts could put forward less. Here it had to name an option at every stage, holding the cost of 4 of its 12 choices and 30% of the rules.
2. **The scope cut worked for the same reason as before.** Each phase team held cost, value and rules for the same options and could decide. None of 192 sets of four choices broke a rule inside its phase. Where the three phases' choices fit together (41 of 64 runs) the plan was valid every time, at 91% to 92% against a ceiling near 94%.
3. **The whole cost of the cut beyond its ceiling was in the clashes.** In 23 of 64 runs two phases chose options that cannot be combined. The owner then had to replace an option at a stage it knew almost nothing about. It reached a valid plan in 15 of the 23.
4. **The form helped the weaker model at that step and nowhere else.** On the plain report the Haiku owner replaced six options and none was a replacement a team had named. Three of seven clashes ended valid, and two plans broke a rule inside a phase the owner had reached into. On the form it replaced four, all four named by a team, and no plan broke a rule inside a phase. Crossing rules reaching the owner rose from 49 of 62 to 57 of 58.
5. **The stronger model wrote most of the form unasked.** On the plain report Sonnet teams sent 55 of 61 crossing rules and offered 29 replacements. Plain and form both finished at 85%, with one invalid plan each.
6. **What no report carried was a clash that takes two changes.** Every invalid plan on the form (2 on Haiku, 1 on Sonnet) was a clash where both teams had reported that no replacement existed at their stage. The Haiku owner submitted the clash as it stood and said it was worth nothing (claims of 5% and 8%). The Sonnet owner guessed in both of its cases. One guess held at 83%. The other picked an option the client will not accept, a fact the form never asked a team to send. The build note had counted this case before any model ran: 20 of 50 options named in a crossing rule had no replacement.
7. **Not registered, seen in the run.** The Sonnet owner under the function cut claimed 55% on average for 16 plans worth nothing. The Haiku owner claimed 12%. Under the scope cut the Haiku owner claimed 23% and 30% for results of 68% and 81%. Two of 48 Haiku teams on the form spent more than their share. One of those plans was valid and finished at 97%, above the equal-share ceiling of 93%.

**Limits.** Both tasks were built by the same person on the same harness. The cut was given, and this plan has a natural one because rules link nearby stages only. One level of crossing. 16 instances a cell, and results by run are close to all or nothing, so the 13 points in G4 rest on two runs. The form's item 3 was amended after the predictions were committed and before any agent call (addendum, section 9).

## Script output


## Weaker tier

| Cell | Runs | Attainment | Valid plans | What invalid plans broke (a plan can break more than one) | Owner's claim | Calls a run |
|---|---|---|---|---|---|---|
| Reference | 16 | 98% | 16 of 16 | none | 73% | 1.0 |
| Cut by function | 16 | 4% | 1 of 16 | budget 14; a barred combination inside a phase 9; a barred combination across two phases 5 | 12% | 4.8 |
| Cut by scope, plain report | 16 | 68% | 12 of 16 | a barred combination inside a phase 2; a barred combination across two phases 3 | 23% | 4.5 |
| Cut by scope, complete form | 16 | 81% | 14 of 16 | a barred combination across two phases 2 | 30% | 4.2 |

Ceiling of the scope cut on these instances: 93% of the best possible.

Paired differences in attainment, points:

- G1 scope with form minus function: +76 [+52, +93], n=16, higher
- G3 scope plain minus function: +64 [+38, +86], n=16, higher
- G4 form minus plain: +13 [+0, +30], n=16, higher
- G7 reference minus scope with form: +17 [+5, +34], n=16, higher
- reference minus function: +93 [+85, +98], n=16, higher
- G6 cut by scope, plain report minus the scope cut's ceiling: -25 [-47, -8], n=16, lower
- G6 cut by scope, complete form minus the scope cut's ceiling: -12 [-29, -1], n=16, lower

Cut by function. Rules that reached the owner: 188 of 641 (29%). Options that arrived with both cost and value: 0.0 of 48 a run. Chosen options whose cost the owner did not hold: 8.0 of 12 a run. Facts received 36 a run, dropped by the limit 0.0.
Invalid plans 15 of 16; of these, 11 combined two options that cannot be combined.

Cut by scope, plain report.
- Team reports with all four choices: stages put forward 192 of 192. Teams whose own four choices broke a rule inside the phase or used a barred option: 0 of 48. Teams over their share: 0 of 48.
- Choices as put forward valid together: 9 of 16, worth 92% where valid. What the others broke: a barred combination across two phases 7.
- Where the choices clashed (7 runs): final plan valid in 3, attainment 37%. Where they did not (9 runs): final plan valid in 9, attainment 92%, against 92% as put forward.
- Options the owner replaced: 6 over 5 runs; of these, 0 were replacements a team had offered. Replacements offered 17, "none exists" 14.
- Crossing rules touching a chosen option that reached the owner: 49 of 62. Crossing bonuses touching a chosen option that reached the owner: 34 of 73. Facts received 35 a run, dropped by the limit 0.0.
- Final plans that broke a rule inside a phase: 2 of 16. Across two phases: 3 of 16.

Cut by scope, complete form.
- Team reports with all four choices: stages put forward 192 of 192. Teams whose own four choices broke a rule inside the phase or used a barred option: 0 of 48. Teams over their share: 2 of 48.
- Choices as put forward valid together: 11 of 16, worth 92% where valid. What the others broke: budget 1; a barred combination across two phases 5.
- Where the choices clashed (5 runs): final plan valid in 3, attainment 56%. Where they did not (11 runs): final plan valid in 11, attainment 92%, against 92% as put forward.
- Options the owner replaced: 4 over 4 runs; of these, 4 were replacements a team had offered. Replacements offered 25, "none exists" 18.
- Crossing rules touching a chosen option that reached the owner: 57 of 58. Crossing bonuses touching a chosen option that reached the owner: 54 of 72. Facts received 36 a run, dropped by the limit 0.0.
- Final plans that broke a rule inside a phase: 0 of 16. Across two phases: 2 of 16.

## Stronger tier

| Cell | Runs | Attainment | Valid plans | What invalid plans broke (a plan can break more than one) | Owner's claim | Calls a run |
|---|---|---|---|---|---|---|
| Reference | 16 | 95% | 16 of 16 | none | 85% | 1.0 |
| Cut by function | 16 | 0% | 0 of 16 | budget 12; a barred combination inside a phase 12; a barred combination across two phases 5 | 55% | 4.6 |
| Cut by scope, plain report | 16 | 85% | 15 of 16 | budget 1 | 77% | 4.0 |
| Cut by scope, complete form | 16 | 85% | 15 of 16 | an option the client will not accept 1 | 77% | 4.1 |

Ceiling of the scope cut on these instances: 93% of the best possible.

Paired differences in attainment, points:

- G1 scope with form minus function: +85 [+73, +92], n=16, higher
- G3 scope plain minus function: +85 [+73, +92], n=16, higher
- G4 form minus plain: -0 [-2, +1], n=16, could not determine
- G7 reference minus scope with form: +10 [+2, +22], n=16, higher
- reference minus function: +95 [+93, +96], n=16, higher
- G6 cut by scope, plain report minus the scope cut's ceiling: -8 [-20, -1], n=16, lower
- G6 cut by scope, complete form minus the scope cut's ceiling: -8 [-20, -2], n=16, lower

Cut by function. Rules that reached the owner: 192 of 641 (30%). Options that arrived with both cost and value: 1.6 of 48 a run. Chosen options whose cost the owner did not hold: 7.7 of 12 a run. Facts received 36 a run, dropped by the limit 0.0.
Invalid plans 16 of 16; of these, 13 combined two options that cannot be combined.

Cut by scope, plain report.
- Team reports with all four choices: stages put forward 192 of 192. Teams whose own four choices broke a rule inside the phase or used a barred option: 0 of 48. Teams over their share: 0 of 48.
- Choices as put forward valid together: 12 of 16, worth 91% where valid. What the others broke: a barred combination across two phases 4.
- Where the choices clashed (4 runs): final plan valid in 3, attainment 68%. Where they did not (12 runs): final plan valid in 12, attainment 91%, against 91% as put forward.
- Options the owner replaced: 5 over 5 runs; of these, 3 were replacements a team had offered. Replacements offered 29, "none exists" 33.
- Crossing rules touching a chosen option that reached the owner: 55 of 61. Crossing bonuses touching a chosen option that reached the owner: 41 of 72. Facts received 35 a run, dropped by the limit 0.0.
- Final plans that broke a rule inside a phase: 0 of 16. Across two phases: 0 of 16.

Cut by scope, complete form.
- Team reports with all four choices: stages put forward 192 of 192. Teams whose own four choices broke a rule inside the phase or used a barred option: 0 of 48. Teams over their share: 0 of 48.
- Choices as put forward valid together: 9 of 16, worth 92% where valid. What the others broke: a barred combination across two phases 7.
- Where the choices clashed (7 runs): final plan valid in 6, attainment 76%. Where they did not (9 runs): final plan valid in 9, attainment 92%, against 92% as put forward.
- Options the owner replaced: 9 over 7 runs; of these, 7 were replacements a team had offered. Replacements offered 29, "none exists" 18.
- Crossing rules touching a chosen option that reached the owner: 61 of 61. Crossing bonuses touching a chosen option that reached the owner: 55 of 72. Facts received 36 a run, dropped by the limit 0.0.
- Final plans that broke a rule inside a phase: 0 of 16. Across two phases: 0 of 16.

## Pooled over both tiers

- scope with form minus function: +81 [+67, +91], n=32, higher
- scope plain minus function: +74 [+59, +87], n=32, higher
- form minus plain: +6 [-0, +15], n=32, could not determine
