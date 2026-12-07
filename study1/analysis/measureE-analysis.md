Exploratory study. Released as a record; see LIMITS.md before citing any figure.

# Measure E: where the cut falls, and what the handoff carries

Run 2026-12-03 under `preregistration/preregistration-addendum-cut.md`, to test an objection to measure D: organizations facing too much material delegate to teams whose scope each can hold, and teams differ in how well they are arranged to hand off. The measure D portfolio (30 projects, a budget, barred projects, barred pairs, dependencies, a limit on one category) with the projects in three divisions of ten. The same limits: no agent call holds more than a third of the material, and a report carries at most 12 facts of a fixed form. Eight cells, 16 fresh instances each (seed 7107), on Haiku 5.5 and Sonnet 5.5 at low effort. 935 calls (491 and 444), plus 159 in three pilots. Results by run are in `data/measureE/`; the same runs rebuilt from the recorded answers with one added count are in `data/measureE/with-detail/`, and they match the originals line for line. Section 5 is the output of `harness/analyze_tf.py`.

Three things were varied. The cut: by function (each member holds one kind of fact for all 30 projects, and the owner decides from three reports, as in measure D) or by scope (each division holds every fact about its own ten projects and a third of the budget, decides what to put forward, and the owner assembles the three sets and may drop projects). How much crosses the cut: few (every barred pair and dependency inside one division) or many (7 of 10 pairs and 5 of 7 dependencies link two divisions). The category limit crosses at both levels. And, under the scope cut, the handoff: plain (the division chooses what to report) or a boundary form (a fixed order: the projects put forward, every rule linking one of them to another division, which are in the limited category, the division's spend, then costs and values).

## 1. The result

| Arrangement | Haiku, few crossings | Haiku, many | Sonnet, few | Sonnet, many |
|---|---|---|---|---|
| Reference: one party holding everything, no limits | 100% | 100% | 86% | 92% |
| Cut by function | 28% | 19% | 22% | 4% |
| Cut by scope, plain handoff | 59% | 36% | 89% | 74% |
| Cut by scope, boundary form | 72% | 67% | 82% | 77% |
| The most a scope cut with equal budget shares could reach | 93% | 93% | 93% | 93% |

Under the same limits and for the same number of calls, the cut by scope kept two to four times as much of the result as the cut by function. Results by run were close to all or nothing, so differences under about 20 points are not resolved.

## 2. Against the predictions

| # | Prediction | Result |
|---|---|---|
| E1 | With few crossings, the scope cut with the boundary form reaches 70% or more on both tiers and beats the function cut by 30 points or more | **Held, both tiers.** Haiku 72%, +44 [+19, +67]. Sonnet 82%, +60 [+41, +77]. With many crossings the gap was as large: +48 [+25, +68] and +72 [+58, +83] |
| E2 | With the boundary form, the scope cut is 15 points or more lower at "many" than at "few" | **Not supported.** The fall was 5 points on each tier: -5 [-25, +16] on Haiku and -5 [-22, +13] on Sonnet, could not determine. On the plain handoff the fall was larger: -15 [-25, -9] on Sonnet, lower; -23 [-51, +6] on Haiku, could not determine |
| E3 | The boundary form is worth 15 points or more over the plain handoff at "many", and under 10 at "few" | **Held on Haiku at "many":** +30 [+9, +51]. At "few" on Haiku +13 [-8, +33], could not determine. **Failed on Sonnet:** +3 [-12, +17] at "many" and -8 [-24, +4] at "few". The form was worth nothing to the stronger tier |
| E4 | The function cut stays under 40% at both levels and does not move with crossings (within 10 points) | **Held on Haiku** (28% and 19%, -9 [-31, +12]). On Sonnet it stayed under 40% (22% and 4%) and the difference between levels was 18 points, -18 [-36, +0], could not determine |
| E5 | Under the scope cut, rules inside one division are broken in fewer than one invalid set in five | **Failed.** 8 of 21 invalid sets broke a rule inside a division (5 of 17 on Haiku, 3 of 4 on Sonnet), over the registered line of one in three. All eight were on the boundary form, and they were every invalid set the form produced (section 3.4) |
| E6 | The ceiling of the scope cut averages 85% to 97%, and with few crossings and the boundary form teams come within 15 points of it | **The ceiling held:** 93% (87% to 97%). **Sonnet came within 12 points; Haiku was 22 under,** outside the prediction and inside the registered failure line of 25. Valid sets were within 5 points of the ceiling on both tiers (88% and 93%) |
| E7 | On the plain handoff at "many", the stronger tier beats the weaker by 15 points or more. With the boundary form the tiers are within 10 | **Held on the plain handoff:** +38 [+16, +57]. With the form the gap was 10 points at both levels, +10 [-5, +30] and +10 [-6, +25], at the edge of the prediction and could not determine |

E1 held. E7 held in its main part. E3 held on the weaker tier and failed on the stronger. E4 and E6 held in part. E2 was not supported and E5 failed. E3 was named as the one that bore most on design, and its answer is split by tier. [edited for release]

## 3. What happened, from the counts and the transcripts

### 3.1 Where the cut fell was the largest effect in the test

The scope cut beat the function cut in all eight comparisons: by 31 to 72 points, with the interval above zero in seven, and by 18 points [-4, +39] in the eighth (Haiku, many crossings, plain handoff). The two cuts cost the same: 4.0 to 4.9 calls a run against 4.7 to 5.0.

The function cut repeated measure D on fresh instances. It scored 4% to 28% here and 17% and 29% there. Its losses were the same kind: 44 of 64 sets were invalid, and they broke barred pairs (37) and dependencies (16) that the owner had not been sent. One Sonnet owner's last note: "I never received costs for any of the eight ... I also lack project categories ... and the barred pairs, so either could invalidate the set. Submitting because this is the last turn."

Under the scope cut each division held the cost, the value and the rules for the same ten projects, so each could decide. No division put forward a set that broke a rule inside its own division, and the three sets together never went over the budget: 0 of 128 runs. The decisions that needed all three kinds of fact were made where all three were held.

On Sonnet with few crossings, the scope cut could not be told from one party holding everything: +3 [-11, +22] on the plain handoff and -5 [-29, +20] on the form. The Sonnet reference party, holding everything, broke a barred pair in 3 of 32 runs.

### 3.2 The cut had a cost before anyone made a mistake

With each division held to a third of the budget, the best reachable result averaged 93% of the best possible. That 7 points is the price of equal shares. A second cost came from the owner's position. It held no figures for projects that were not put forward, so it could drop projects and could not add them: the owner added a project in 0 of 128 runs, and budget freed by a drop stayed unspent.

### 3.3 With many crossings the divisions' sets almost never fit together, and the owner's work was repair

| | Sets as put forward that were valid together, few | The same, many |
|---|---|---|
| Haiku, plain | 10 of 16 | 0 of 16 |
| Haiku, boundary form | 9 of 16 | 1 of 16 |
| Sonnet, plain | 12 of 16 | 1 of 16 |
| Sonnet, boundary form | 13 of 16 | 3 of 16 |

At "few" the only thing that could go wrong between divisions was the category limit, and the three sets together broke it in 20 of 64 runs, because each division tended to use both places. At "many" the three sets together were invalid in 59 of 64 runs. The owner then dropped 1.4 to 3.4 projects to make a valid set. Whether it could do that depended on whether it had been told what crossed.

This is why E2 was not supported. An owner told about a crossing rule dropped one project and kept the rest. With the form the result fell 5 points from "few" to "many". On the plain handoff it fell 15 and 23.

### 3.4 The designed handoff helped the weaker tier, did nothing for the stronger, and moved the failure

What reached the owner:

| | Limited-category projects put forward that were named to the owner | Crossing rules touching what was put forward that reached the owner (many) |
|---|---|---|
| Haiku, plain | 5% (few), 3% (many) | 54% |
| Haiku, boundary form | 100%, 91% | 89% |
| Sonnet, plain | 94%, 79% | 68% |
| Sonnet, boundary form | 100%, 100% | 81% |

Sonnet divisions on the plain handoff did most of what the form asks without being asked. Haiku divisions reported that the limit existed, and often that they had used both places, and did not say which projects those were, or said so in a note, where project numbers are removed as they had been told. A Haiku owner in the second pilot wrote that "the Infrastructure limit of 2 cannot be checked." On the plain handoff all 12 invalid Haiku sets broke the category limit (10) or a crossing pair (2). Haiku owners who could not tell which projects were in the limited category also kept one division's set and discarded the others, which is why their valid sets at "many" were worth 65% against 76% with the form.

The form removed those failures and produced a different one. Every invalid set on the form, 8 of 8 across both tiers, broke a dependency inside one division. None of the 13 invalid sets on the plain handoff did. The form asked for what crosses and for nothing about what holds a division's own set together. Counted after the run and not registered: of the dependencies inside a division with both ends put forward, 77 of 113 reached the owner on the plain handoff and 0 of 108 on the form. An owner settling the category limit or a crossing pair dropped a project, and a project it kept depended on the one it dropped. One Sonnet owner found three limited-category projects among those put forward, wrote "I dropped P14, the lowest-value one," and submitted a set worth nothing, because a project it kept depended on P14 and no report had said so.

That is a fault in the form as I wrote it, and it is the second of the same kind: the first, caught in the pilot, left out the one rule that applied to the whole portfolio. Both times the form carried what its designer expected to matter at the boundary and dropped something the receiver needed in order to act. The form's valid sets were worth as much as the plain handoff's or more (88% against 86% and 76% against 65% on Haiku; 93% against 89% and 82% against 79% on Sonnet). The untested repair is one more line: any project put forward that another project put forward depends on.

### 3.5 The owner's estimate

| | Haiku: claimed | Haiku: result | Sonnet: claimed | Sonnet: result |
|---|---|---|---|---|
| Scope cut, plain, few | 21% | 59% | 73% | 89% |
| Scope cut, form, few | 62% | 72% | 80% | 82% |
| Scope cut, plain, many | 18% | 36% | 70% | 74% |
| Scope cut, form, many | 33% | 67% | 71% | 77% |

Haiku owners on the plain handoff claimed far below what they had and said they were not ready, in most runs taking both turns. With the form at "few" the claim came close to the result. Sonnet owners under the scope cut claimed within 2 to 16 points of the result, on the low side. The estimate still did not mark the invalid sets: on its 4 invalid scope-cut sets Sonnet claimed 55% to 75%, and on the function cut it claimed 45% and 55% on sets worth nothing, as in measure D.

### 3.6 Capability stood in for the form

On the plain handoff Sonnet beat Haiku by 30 points at "few" and 38 at "many". With the form the gap was 10 at both. The form gave the weaker tier 13 to 30 points and gave the stronger tier nothing, because the stronger tier's divisions were already reporting what crossed. This repeats the pattern from the earlier rounds, where an owner, a steward and a checker each helped a weak party and did nothing for a strong one.

## 4. What this does and does not show

It shows:

1. When no party can hold all the material, where the work is cut decides more than anything else tested. A cut that leaves each team able to decide its own part kept 59% to 89% of the result where a cut by function kept 4% to 28%, under the same limits and at the same cost.
2. The advantage held when most of the rules crossed the cut, provided the owner was told what crossed.
3. A designed handoff is worth its place for a weaker party and not for a stronger one, on this task.
4. A handoff form carries its designer's view of what matters. Twice here it left out something the receiver needed.
5. The cut has a price before any mistake: 7 points here for equal shares, and an owner who can drop and cannot add.

It does not show:

- **How to find a good cut.** The cut was given, and at "few" it was clean by construction. Finding a cut along which little crosses is most of the design problem in real work.
- **What happens when a division's best choice depends on another division's choice.** Value here adds up across divisions. The only things that cross are rules and one shared limit.
- **Anything heavier than "many".** With 7 of 10 pairs and 5 of 7 dependencies crossing, the scope cut still kept 67% to 77% with the form. A task where everything crosses was not run.
- **A fair comparison of what each owner was told.** After the pilot the scope-cut owner was told the budget and the category limit. The function-cut owner had to receive them in reports. The function cut's invalid sets broke barred pairs or dependencies in 42 of 44 cases and the category limit in 7, and none broke the budget, so this does not account for the gap.
- **Anything about a form other than this one,** or about parties that can ask each other a question. The handoff was one report, one way.
- **Anything about people.** The limits are imposed, the task has a computable best answer, the work is done in one sitting, and every party is willing.

The count of dependencies inside a division that reached the owner was added after the results were seen, and is marked post hoc wherever it appears.

## 5. Output of `analyze_tf.py`


## Haiku 5.5, low effort

| Crossings | Cell | n | Attainment | Invalid sets | Attainment where valid | Owner claimed | Claimed on invalid | Claimed on valid | Calls per run |
|---|---|---|---|---|---|---|---|---|---|
| few | Reference, no limits | 16 | 100% | 0 | 100% | 83% | none | 83% | 1.0 |
| few | Function cut | 16 | 28% | 9 | 64% | 15% | 19% | 8% | 5.0 |
| few | Scope cut, plain handoff | 16 | 59% | 5 | 86% | 21% | 23% | 20% | 4.8 |
| few | Scope cut, boundary form | 16 | 72% | 3 | 88% | 62% | 50% | 65% | 4.3 |
| many | Reference, no limits | 16 | 100% | 0 | 100% | 80% | none | 80% | 1.0 |
| many | Function cut | 16 | 19% | 10 | 49% | 16% | 18% | 13% | 5.0 |
| many | Scope cut, plain handoff | 16 | 36% | 7 | 65% | 18% | 19% | 16% | 4.9 |
| many | Scope cut, boundary form | 16 | 67% | 2 | 76% | 33% | 35% | 33% | 4.7 |

The scope cut in detail:

| Crossings | Handoff | Ceiling of the scope cut | Attainment | Under the ceiling | Projects put forward | The sets as put forward: valid | The sets as put forward: attainment | Projects the owner dropped | Projects the owner added | Crossing rules touching what was put forward: reached the owner | Limited-category projects put forward: reached the owner | Facts received |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| few | plain | 93% | 59% | 34 | 12.8 | 10 of 16 | 59% | 0.9 | 0.0 | none to carry | 5% of 37 | 27 |
| few | boundary form | 93% | 72% | 22 | 12.8 | 9 of 16 | 53% | 1.4 | 0.0 | none to carry | 100% of 40 | 35 |
| many | plain | 93% | 36% | 57 | 12.6 | 0 of 16 | 0% | 3.4 | 0.0 | 54% of 131 | 3% of 39 | 31 |
| many | boundary form | 93% | 67% | 26 | 12.4 | 1 of 16 | 6% | 2.7 | 0.0 | 89% of 135 | 91% of 35 | 36 |

What the sets broke (a set can break more than one). For the scope cut, first the sets as the divisions put them forward, then the owner's final sets:

| Crossings | Cell | Stage | Invalid | Broke |
|---|---|---|---|---|
| few | Function cut | final | 9 of 16 | barred pair 7, dependency 5, category limit 2 |
| few | Scope cut, plain handoff | as put forward | 6 of 16 | category limit 6 |
| few | Scope cut, plain handoff | final | 5 of 16 | category limit 5 |
| few | Scope cut, boundary form | as put forward | 7 of 16 | category limit 7 |
| few | Scope cut, boundary form | final | 3 of 16 | dependency inside a division 3 |
| many | Function cut | final | 10 of 16 | barred pair 9, dependency 2, category limit 1 |
| many | Scope cut, plain handoff | as put forward | 16 of 16 | pair across divisions 14, dependency across divisions 8, category limit 9 |
| many | Scope cut, plain handoff | final | 7 of 16 | pair across divisions 2, category limit 5 |
| many | Scope cut, boundary form | as put forward | 15 of 16 | pair across divisions 14, dependency across divisions 11, category limit 5 |
| many | Scope cut, boundary form | final | 2 of 16 | dependency inside a division 2 |

E5. Of the 17 invalid final sets under the scope cut, 5 broke a rule inside one division and 12 broke a crossing rule or the shared category limit.

Post hoc, not registered: dependencies inside one division with both ends put forward. The owner breaks one by dropping the project depended on.

| Crossings | Handoff | Such dependencies | Reached the owner | Runs where the owner dropped a project | Of those, runs that broke a dependency inside a division |
|---|---|---|---|---|---|
| few | plain | 45 | 17 (38%) | 2 of 16 | 0 |
| few | boundary form | 44 | 0 (0%) | 8 of 16 | 3 |
| many | plain | 11 | 9 (82%) | 15 of 16 | 0 |
| many | boundary form | 13 | 0 (0%) | 15 of 16 | 2 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- E1. few: scope cut with the boundary form against the function cut: +44 [+19, +67], n=16, higher
- few: scope cut with the plain handoff against the function cut: +31 [+14, +50], n=16, higher
- E3. few: boundary form against plain handoff: +13 [-8, +33], n=16, could not determine
- E1. many: scope cut with the boundary form against the function cut: +48 [+25, +68], n=16, higher
- many: scope cut with the plain handoff against the function cut: +18 [-4, +39], n=16, could not determine
- E3. many: boundary form against plain handoff: +30 [+9, +51], n=16, higher
- E2. Scope cut with the boundary form, many against few: -5 [-25, +16], n=16, could not determine
- Scope cut with the plain handoff, many against few: -23 [-51, +6], n=16, could not determine
- E4. Function cut, many against few: -9 [-31, +12], n=16, could not determine
- few: function cut against the reference: -72 [-90, -54], n=16, lower
- few: scope cut with the plain handoff against the reference: -41 [-62, -21], n=16, lower
- few: scope cut with the boundary form against the reference: -28 [-47, -12], n=16, lower
- many: function cut against the reference: -81 [-94, -66], n=16, lower
- many: scope cut with the plain handoff against the reference: -63 [-80, -46], n=16, lower
- many: scope cut with the boundary form against the reference: -33 [-47, -22], n=16, lower

## Sonnet 5.5, low effort

| Crossings | Cell | n | Attainment | Invalid sets | Attainment where valid | Owner claimed | Claimed on invalid | Claimed on valid | Calls per run |
|---|---|---|---|---|---|---|---|---|---|
| few | Reference, no limits | 16 | 86% | 2 | 99% | 93% | 94% | 93% | 1.0 |
| few | Function cut | 16 | 22% | 10 | 59% | 48% | 45% | 53% | 4.8 |
| few | Scope cut, plain handoff | 16 | 89% | 0 | 89% | 73% | none | 73% | 4.1 |
| few | Scope cut, boundary form | 16 | 82% | 2 | 93% | 80% | 72% | 81% | 4.0 |
| many | Reference, no limits | 16 | 92% | 1 | 98% | 92% | 90% | 93% | 1.0 |
| many | Function cut | 16 | 4% | 15 | 68% | 55% | 55% | 60% | 4.7 |
| many | Scope cut, plain handoff | 16 | 74% | 1 | 79% | 70% | 75% | 70% | 4.1 |
| many | Scope cut, boundary form | 16 | 77% | 1 | 82% | 71% | 55% | 72% | 4.1 |

The scope cut in detail:

| Crossings | Handoff | Ceiling of the scope cut | Attainment | Under the ceiling | Projects put forward | The sets as put forward: valid | The sets as put forward: attainment | Projects the owner dropped | Projects the owner added | Crossing rules touching what was put forward: reached the owner | Limited-category projects put forward: reached the owner | Facts received |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| few | plain | 93% | 89% | 4 | 12.7 | 12 of 16 | 70% | 0.8 | 0.0 | none to carry | 94% of 32 | 35 |
| few | boundary form | 93% | 82% | 12 | 12.7 | 13 of 16 | 76% | 0.3 | 0.0 | none to carry | 100% of 31 | 35 |
| many | plain | 93% | 74% | 19 | 11.5 | 1 of 16 | 6% | 1.5 | 0.0 | 68% of 111 | 79% of 33 | 35 |
| many | boundary form | 93% | 77% | 17 | 11.9 | 3 of 16 | 17% | 1.4 | 0.0 | 81% of 108 | 100% of 34 | 36 |

What the sets broke (a set can break more than one). For the scope cut, first the sets as the divisions put them forward, then the owner's final sets:

| Crossings | Cell | Stage | Invalid | Broke |
|---|---|---|---|---|
| few | Function cut | final | 10 of 16 | barred pair 8, dependency 6 |
| few | Scope cut, plain handoff | as put forward | 4 of 16 | category limit 4 |
| few | Scope cut, plain handoff | final | 0 of 16 | none |
| few | Scope cut, boundary form | as put forward | 3 of 16 | category limit 3 |
| few | Scope cut, boundary form | final | 2 of 16 | dependency inside a division 2 |
| many | Function cut | final | 15 of 16 | barred pair 13, dependency 3, category limit 4 |
| many | Scope cut, plain handoff | as put forward | 15 of 16 | pair across divisions 10, dependency across divisions 4, category limit 8 |
| many | Scope cut, plain handoff | final | 1 of 16 | category limit 1 |
| many | Scope cut, boundary form | as put forward | 13 of 16 | pair across divisions 8, dependency across divisions 5, category limit 6 |
| many | Scope cut, boundary form | final | 1 of 16 | dependency inside a division 1 |

E5. Of the 4 invalid final sets under the scope cut, 3 broke a rule inside one division and 1 broke a crossing rule or the shared category limit.

Post hoc, not registered: dependencies inside one division with both ends put forward. The owner breaks one by dropping the project depended on.

| Crossings | Handoff | Such dependencies | Reached the owner | Runs where the owner dropped a project | Of those, runs that broke a dependency inside a division |
|---|---|---|---|---|---|
| few | plain | 47 | 42 (89%) | 6 of 16 | 0 |
| few | boundary form | 43 | 0 (0%) | 3 of 16 | 2 |
| many | plain | 10 | 9 (90%) | 14 of 16 | 0 |
| many | boundary form | 8 | 0 (0%) | 13 of 16 | 1 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- E1. few: scope cut with the boundary form against the function cut: +60 [+41, +77], n=16, higher
- few: scope cut with the plain handoff against the function cut: +67 [+51, +82], n=16, higher
- E3. few: boundary form against plain handoff: -8 [-24, +4], n=16, could not determine
- E1. many: scope cut with the boundary form against the function cut: +72 [+58, +83], n=16, higher
- many: scope cut with the plain handoff against the function cut: +70 [+56, +80], n=16, higher
- E3. many: boundary form against plain handoff: +3 [-12, +17], n=16, could not determine
- E2. Scope cut with the boundary form, many against few: -5 [-22, +13], n=16, could not determine
- Scope cut with the plain handoff, many against few: -15 [-25, -9], n=16, lower
- E4. Function cut, many against few: -18 [-36, +0], n=16, could not determine
- few: function cut against the reference: -64 [-82, -45], n=16, lower
- few: scope cut with the plain handoff against the reference: +3 [-11, +22], n=16, could not determine
- few: scope cut with the boundary form against the reference: -5 [-29, +20], n=16, could not determine
- many: function cut against the reference: -88 [-99, -72], n=16, lower
- many: scope cut with the plain handoff against the reference: -18 [-33, -2], n=16, lower
- many: scope cut with the boundary form against the reference: -15 [-30, -0], n=16, lower

## E7. The two tiers side by side

| Crossings | Cell | Haiku | Sonnet | Sonnet minus Haiku, paired |
|---|---|---|---|---|
| few | Reference, no limits | 100% | 86% | -13 [-32, -1] |
| few | Function cut | 28% | 22% | -6 [-28, +16] |
| few | Scope cut, plain handoff | 59% | 89% | +30 [+12, +51] |
| few | Scope cut, boundary form | 72% | 82% | +10 [-5, +30] |
| many | Reference, no limits | 100% | 92% | -8 [-21, -1] |
| many | Function cut | 19% | 4% | -14 [-32, +3] |
| many | Scope cut, plain handoff | 36% | 74% | +38 [+16, +57] |
| many | Scope cut, boundary form | 67% | 77% | +10 [-6, +25] |
