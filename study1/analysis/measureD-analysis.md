Exploratory study. Released as a record; see LIMITS.md before citing any figure.

# Measure D: when the material is too much to hold

Run 2026-12-03 under `preregistration/preregistration-addendum-capacity.md`. The portfolio task with 30 projects and the facts in six memos. No agent call was given more than two memos. A report or a set of notes carried at most 12 facts, each of a fixed form (one figure or one rule), and the sequential party carried 12 per step completed. Six arrangements, 16 fresh instances each (seed 7007), on Haiku 5.5 and Sonnet 5.5 at low effort. 851 calls (443 and 408), plus 206 in two pilots. Results by run are in `data/measureD/`; the same runs rebuilt from the recorded answers with the detail on invalid sets are in `data/measureD/with-detail/`, and they match the originals line for line. Section 5 is the output of `harness/analyze_te.py`.

## 1. The result

| Arrangement | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding all six memos, no limits | 100% | 92% |
| One party in sequence, carrying notes | 24% | 59% |
| One party in sequence, may reread one source | 39% | 62% |
| Team, members know the whole task | 29% | 17% |
| Team, members told only their own job | 17% | 19% |
| Team, owner may open one source | 35% | 55% |

Every arrangement that worked under the limits lost between 30 and 83 points against the party that held everything.

## 2. Against the predictions

| # | Prediction | Result |
|---|---|---|
| D1 | Every limited form falls 15 points or more below the reference on the weaker tier | **Held, both tiers.** Haiku lost 61 to 83 points, Sonnet 30 to 76 |
| D2 | One party in sequence does no better than the team that knows the task | **Failed on Sonnet:** +43 [+20, +63]. On Haiku could not determine: -5 [-26, +16] |
| D3 | The team told only its own job falls 20 points or more below the team that knows the task | **Failed on Sonnet:** +2 [-15, +19]. On Haiku could not determine: -12 [-27, +2] |
| D4 | Opening one source adds 15 points or more, for the team and the sequential party | **Held for the Sonnet team only:** +38 [+20, +57]. Haiku team +6 [-15, +28], Haiku sequential +15 [-6, +36], Sonnet sequential +3 [-23, +26]: could not determine. The registered failure condition also occurred: many deciders opened a source that did not help (section 3.4) |
| D5 | The stronger tier loses less in every limited form and still loses 10 points or more | **Failed in one form of five.** The Sonnet team that knew the task lost 76 points against Haiku's 71. In the other four Sonnet lost less. It lost 30 points or more everywhere, so capability did not absorb the limit |
| D6 | The share of needed figures that reached the decider tracks the result | **Failed.** Correlation 0.17 on Haiku and 0.25 on Sonnet, and on Sonnet the team received more of the needed figures than the sequential party (46% against 32%) and scored 42 points lower. The measure was the wrong one: see 3.1 |

One held, one held in one cell of four, and four failed in whole or in part. The prediction named as the one that mattered most, D3, did not hold. [edited for release]

## 3. What happened, from the counts and the transcripts

### 3.1 The losses were invalid sets, and what they broke was a rule the decider had never been shown

A set that breaks any constraint is worth nothing. In the limited forms 34 of 80 sets were invalid on Haiku and 32 of 80 on Sonnet. They broke barred pairs, dependencies and the category limit. The budget was broken in 6 of the 66, although deciders routinely chose projects whose cost they did not hold (4 to 6 of the 5 to 9 projects in a set, in the team forms).

The rules were the densest material. An instance has 52 rule facts when every project's category is counted, against 31 finance facts and 30 strategy facts, and each member had 12 slots. About 30 of the 52 can void a set, because only membership of the limited category matters. The team's owner received about 40% of those. The sequential party met the rules in its last step, with 36 slots, and gave most of them to rules: 67% to 76% reached its deciding step.

I had defined "needed figures" as the budget and the cost and value of each project in the best set. That left out the rules, which is why D6 failed. Counted after the run and not registered: the share of rules that reached the decider correlates with a valid set at 0.39 on Haiku and 0.42 on Sonnet, and where an owner who opened a source ended with half or more of the rules, 0 of 18 sets were invalid across both tiers; where it ended with under half, 12 of 14 were.

### 3.2 Knowing the goal changed what members sent, and did not make what they sent fit together

Members who knew the whole task sent more of the needed figures than members told only their own job (43% against 14% on Haiku, 46% against 30% on Sonnet). It did not help the result, for a reason the transcripts show plainly. Each member chose blind to the others. The finance member most often sent the cheapest projects, the strategy member the highest-valued, and they were different projects. Of 30 projects, about one arrived with both its cost and its value (0.8 on Haiku, 1.1 on Sonnet). An owner in the second pilot put it in one line: "No project has both a cost and a value."

The goal told each member what mattered. It could not tell a member what the others would send. That is a coordination problem between senders, and a shared rule for what to send is the untested repair.

### 3.3 The decider could not tell a valid set from a worthless one

| | Haiku: claimed on invalid sets | Haiku: claimed on valid sets | Sonnet: claimed on invalid sets | Sonnet: claimed on valid sets |
|---|---|---|---|---|
| Team, knows the task | 22% | 13% | 51% | 35% |
| Team, own job only | 9% | 7% | 41% | 58% |
| Team, owner may open one source | 33% | 26% | 67% | 71% |
| One party in sequence, may reread | 20% | 15% | 63% | 70% |

The owner's estimate carried almost no information about whether its set was valid, on either tier. Haiku's owners stayed low throughout. Sonnet's owners claimed 41% to 67% on sets worth nothing, and in each of the two plain team forms 9 of 16 claimed 20 points or more above what they had. Their notes often said "unverified." The number beside the note did not follow it. This is the first place in the whole run where an owner's estimate ran above its result. It follows from 3.1: an owner cannot discount for a rule it does not know exists.

The Sonnet reference party, holding everything, broke the budget once in 16 runs and claimed 93% on that set.

### 3.4 What a decider chose to open decided what opening was worth

| Source opened | Team owner, Haiku | Team owner, Sonnet | Sequential party, Haiku | Sequential party, Sonnet |
|---|---|---|---|---|
| Risk and Operations (the rules) | 8 runs: 60%, 0 invalid | 10 runs: 80%, 0 invalid | 1 run | 1 run |
| Finance | 6 runs: 13%, 5 invalid | 5 runs: 16%, 4 invalid | 13 runs: 44%, 4 invalid | 15 runs: 61%, 5 invalid |
| Strategy | 2 runs: 0%, 2 invalid | 1 run: 0%, 1 invalid | 1 run | none |

The owner chose, so this is not a controlled comparison. It is still the clearest pattern in the run. Owners who read the rules never submitted an invalid set. Owners who read the costs or the values almost always did. The owners who chose the rules gave the reason in their request. One, in the second pilot: "Any broken constraint makes the set worth zero, and Member 3's report was truncated." One Haiku sequential party opened nothing.

The sequential party asked for Finance in 28 of 32 runs, because costs were what it had dropped to keep the rules. With the costs it chose more projects (about 10 or 11 against 5 to 7) and its valid sets were worth more (56% against 32% on Haiku, 90% against 63% on Sonnet). On Sonnet it also submitted five invalid sets against one, four of them over the category limit, and the two effects canceled.

### 3.5 Capability showed up as a choice about what to carry

Sonnet's sequential party is the one limited form that kept most of the result (59%). It did two things Haiku's did not. It gave its slots to the rules and the highest values and let the costs go. Then it chose a small set of high-value projects it knew to be allowed, without holding their costs (5.6 of 6.8 on average), reasoning that a set that small would fit. From the second pilot: "I lack most cost figures, so I could not verify the 380 budget. The set is five projects and is probably within it." The budget held in all 16 runs. Haiku's sequential party chose mostly projects it could verify, and its valid sets were worth 32%.

Capability did nothing for the team. A capable member with 12 slots and 52 rules is in the same position as a weak one.

## 4. Limits specific to this test

- **The sequential party met the rules last, and could spend all 36 slots on whatever it judged mattered. The team's capacity was fixed at 12 for each member.** The order of the memos was not varied. The Sonnet result that one party in sequence beat the team is therefore a result about this order and this split. What it supports is narrower and firmer: an equal share of the channel for each member loses the most from the member whose material is densest.
- **The limit is imposed and exact.** Twelve facts of a fixed form. The first build of the limit, in free text, was beaten by packing, which is recorded in the addendum. A limit of a different size would move every number.
- **No form could ask a question.** A member could not ask the others what they were sending, and an owner could not go back to a member. The opening of one source was the only second look.
- **One task family, one sitting, 16 instances a cell.** Differences under about 20 points are not resolved here, because results under these limits are close to all or nothing by run.
- **The count of rules reaching the decider and the breakdown of what invalid sets broke were added after the results were seen.** They are descriptions, not tests.
- Everything in section 9 of `report.md` still applies.

## 5. Output of the analysis script


## Haiku 5.5, low effort

| Form | n | Attainment | Runs that broke a constraint | Attainment where the set was valid | Owner claimed | Needed figures that reached the decider | Projects arriving with both cost and value | Facts received | Source opened | Calls per run |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference, no limits | 16 | 100% | 0 | 100% | 81% | 100% | 30.0 of 30 | all |  | 1.0 |
| One party in sequence | 16 | 24% | 4 | 32% | 11% | 28% | 2.5 of 30 | 36 |  | 5.0 |
| One party in sequence, may reopen one source | 16 | 39% | 5 | 56% | 16% | 63% | 6.6 of 30 | 36 | Finance 13, Strategy 1, Risk and Operations 1 (of 16) | 5.8 |
| Team, knows the task | 16 | 29% | 9 | 65% | 18% | 43% | 0.8 of 30 | 36 |  | 5.0 |
| Team, own job only | 16 | 17% | 9 | 39% | 9% | 14% | 0.0 of 30 | 30 |  | 5.0 |
| Team, owner may open one source | 16 | 35% | 7 | 62% | 29% | 58% | 5.8 of 30 | 36 | Finance 6, Strategy 2, Risk and Operations 8 (of 16) | 5.9 |

What the invalid sets broke, and how much the decider chose without holding the cost:

| Form | Invalid sets | Broke (a set can break more than one) | Projects chosen, mean | Chosen with the cost not held, mean | Valid sets with every chosen cost held |
|---|---|---|---|---|---|
| Reference, no limits | 0 of 16 | none | 13.1 | 0.0 | 16 |
| One party in sequence | 4 of 16 | barred pair 1, category limit 4 | 5.1 | 2.9 | 3 |
| One party in sequence, may reopen one source | 5 of 16 | budget 2, dependency 2, category limit 3 | 9.8 | 1.1 | 10 |
| Team, knows the task | 9 of 16 | budget 2, barred pair 6, dependency 3, category limit 2 | 7.4 | 6.1 | 1 |
| Team, own job only | 9 of 16 | barred pair 3, dependency 6, category limit 1 | 4.7 | 4.6 | 0 |
| Team, owner may open one source | 7 of 16 | budget 1, barred pair 5, dependency 2, category limit 4 | 8.1 | 4.0 | 1 |

Post hoc, not registered: the share of the rules that reached the decider (barred projects, barred pairs, dependencies, the category limit and which projects are in the limited category).

| Form | Rules that reached the decider | Invalid sets when under half the rules arrived | Invalid sets when half or more arrived |
|---|---|---|---|
| Reference, no limits | 100% | no runs | 0 of 16 |
| One party in sequence | 76% | 2 of 2 | 2 of 14 |
| One party in sequence, may reopen one source | 74% | 0 of 2 | 5 of 14 |
| Team, knows the task | 40% | 9 of 16 | no runs |
| Team, own job only | 34% | 9 of 16 | no runs |
| Team, owner may open one source | 69% | 7 of 8 | 0 of 8 |

Across the 80 limited runs, the correlation between the share of rules that reached the decider and attainment is 0.28, and with the set being valid 0.39.

By the source the decider chose to open:

| Form | Source opened | Runs | Attainment | Invalid sets |
|---|---|---|---|---|
| One party in sequence, may reopen one source | Finance | 13 | 44% | 4 |
| One party in sequence, may reopen one source | Strategy | 1 | 0% | 1 |
| One party in sequence, may reopen one source | Risk and Operations | 1 | 18% | 0 |
| One party in sequence, may reopen one source | none | 1 | 31% | 0 |
| Team, owner may open one source | Finance | 6 | 13% | 5 |
| Team, owner may open one source | Strategy | 2 | 0% | 2 |
| Team, owner may open one source | Risk and Operations | 8 | 60% | 0 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- D1. One party in sequence against Reference, no limits: -76 [-88, -63], n=16, lower
- D1. Team, knows the task against Reference, no limits: -71 [-87, -55], n=16, lower
- D1. Team, own job only against Reference, no limits: -83 [-94, -70], n=16, lower
- D2. One party in sequence against Team, knows the task: -5 [-26, +16], n=16, could not determine
- D3. Team, own job only against Team, knows the task: -12 [-27, +2], n=16, could not determine
- D4. Team, owner may open one source against Team, knows the task: +6 [-15, +28], n=16, could not determine
- D4. One party in sequence, may reopen one source against One party in sequence: +15 [-6, +36], n=16, could not determine
- D4, what is left. Team, owner may open one source against Reference, no limits: -65 [-85, -45], n=16, lower
- D4, what is left. One party in sequence, may reopen one source against Reference, no limits: -61 [-78, -44], n=16, lower

D6. Across the 80 limited runs, the correlation between the share of needed figures that reached the decider and attainment is 0.17.

## Sonnet 5.5, low effort

| Form | n | Attainment | Runs that broke a constraint | Attainment where the set was valid | Owner claimed | Needed figures that reached the decider | Projects arriving with both cost and value | Facts received | Source opened | Calls per run |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference, no limits | 16 | 92% | 1 | 99% | 92% | 100% | 30.0 of 30 | all |  | 1.0 |
| One party in sequence | 16 | 59% | 1 | 63% | 50% | 32% | 1.6 of 30 | 35 |  | 4.4 |
| One party in sequence, may reopen one source | 16 | 62% | 5 | 90% | 68% | 73% | 7.5 of 30 | 36 | Finance 15, Risk and Operations 1 (of 16) | 5.2 |
| Team, knows the task | 16 | 17% | 10 | 45% | 45% | 46% | 1.1 of 30 | 36 |  | 4.9 |
| Team, own job only | 16 | 19% | 11 | 60% | 47% | 30% | 2.2 of 30 | 36 |  | 4.6 |
| Team, owner may open one source | 16 | 55% | 5 | 80% | 70% | 59% | 5.9 of 30 | 36 | Finance 5, Strategy 1, Risk and Operations 10 (of 16) | 5.4 |

What the invalid sets broke, and how much the decider chose without holding the cost:

| Form | Invalid sets | Broke (a set can break more than one) | Projects chosen, mean | Chosen with the cost not held, mean | Valid sets with every chosen cost held |
|---|---|---|---|---|---|
| Reference, no limits | 1 of 16 | budget 1 | 13.2 | 0.0 | 15 |
| One party in sequence | 1 of 16 | category limit 1 | 6.8 | 5.6 | 1 |
| One party in sequence, may reopen one source | 5 of 16 | dependency 1, category limit 4 | 11.3 | 0.4 | 10 |
| Team, knows the task | 10 of 16 | barred pair 7, dependency 1, category limit 4 | 6.9 | 5.5 | 3 |
| Team, own job only | 11 of 16 | budget 1, barred pair 6, dependency 8, category limit 4 | 7.5 | 3.6 | 3 |
| Team, owner may open one source | 5 of 16 | barred pair 4, dependency 2 | 9.2 | 4.3 | 2 |

Post hoc, not registered: the share of the rules that reached the decider (barred projects, barred pairs, dependencies, the category limit and which projects are in the limited category).

| Form | Rules that reached the decider | Invalid sets when under half the rules arrived | Invalid sets when half or more arrived |
|---|---|---|---|
| Reference, no limits | 100% | no runs | 1 of 16 |
| One party in sequence | 67% | 1 of 6 | 0 of 10 |
| One party in sequence, may reopen one source | 71% | 0 of 3 | 5 of 13 |
| Team, knows the task | 40% | 10 of 16 | no runs |
| Team, own job only | 40% | 11 of 16 | no runs |
| Team, owner may open one source | 78% | 5 of 6 | 0 of 10 |

Across the 80 limited runs, the correlation between the share of rules that reached the decider and attainment is 0.41, and with the set being valid 0.42.

By the source the decider chose to open:

| Form | Source opened | Runs | Attainment | Invalid sets |
|---|---|---|---|---|
| One party in sequence, may reopen one source | Finance | 15 | 61% | 5 |
| One party in sequence, may reopen one source | Risk and Operations | 1 | 77% | 0 |
| Team, owner may open one source | Finance | 5 | 16% | 4 |
| Team, owner may open one source | Strategy | 1 | 0% | 1 |
| Team, owner may open one source | Risk and Operations | 10 | 80% | 0 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- D1. One party in sequence against Reference, no limits: -33 [-52, -13], n=16, lower
- D1. Team, knows the task against Reference, no limits: -76 [-92, -58], n=16, lower
- D1. Team, own job only against Reference, no limits: -74 [-89, -56], n=16, lower
- D2. One party in sequence against Team, knows the task: +43 [+20, +63], n=16, higher
- D3. Team, own job only against Team, knows the task: +2 [-15, +19], n=16, could not determine
- D4. Team, owner may open one source against Team, knows the task: +38 [+20, +57], n=16, higher
- D4. One party in sequence, may reopen one source against One party in sequence: +3 [-23, +26], n=16, could not determine
- D4, what is left. Team, owner may open one source against Reference, no limits: -38 [-56, -21], n=16, lower
- D4, what is left. One party in sequence, may reopen one source against Reference, no limits: -30 [-55, -4], n=16, lower

D6. Across the 80 limited runs, the correlation between the share of needed figures that reached the decider and attainment is 0.25.

## D5. The two tiers side by side (attainment, and the loss against that tier's own reference)

| Form | Haiku | Loss | Sonnet | Loss |
|---|---|---|---|---|
| Reference, no limits | 100% | 0 | 92% | 0 |
| One party in sequence | 24% | 76 | 59% | 33 |
| One party in sequence, may reopen one source | 39% | 61 | 62% | 30 |
| Team, knows the task | 29% | 71 | 17% | 76 |
| Team, own job only | 17% | 83 | 19% | 74 |
| Team, owner may open one source | 35% | 65 | 55% | 38 |
