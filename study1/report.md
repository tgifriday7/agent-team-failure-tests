Exploratory study. Released as a record; see LIMITS.md before citing any figure.

**This report is published as it was written, with private material removed. Several of its figures do not survive a stricter re-analysis, including, in section 1, the 12-point cost of different readings of the goal, the stronger first desk recovering 69% of the gap, the stronger reader following a bare number more closely, and the cost line raising the result. `CLAIMS.md` gives the status of every headline claim, and `LIMITS.md` explains why.**

# Research 9: Patterns of multi-party work, tested on agent teams (researched 2026-12-01 to 2026-12-04)

Study owner: Brandon Freitag, who set the question. The lead, an AI agent, designed, built, ran and analyzed the experiments and wrote this report.

The question: any work done by more than one party has to be defined, structured, motivated, communicated, measured, executed and learned from, and the people building multi-agent systems are now solving those seven problems without the organizational research. The study asked:
- What patterns of work lead to the best result, for human teams, mixed teams and all-agent teams, including what causes failure.
- How to put them in place. [edited for release]
- A tested way to equip agents for team work.

The design was revised twice. Success means the best result against what was possible, at what effort, honestly reported, not a right answer. And the first question is the form of organization: one party with everything, or a divided team, with the breakpoints as what makes division fail. Mixed human and agent work was deferred until the all-agent results were understood.

**This file is mostly evidence about agents.** It ran about 24,500 team-agent calls across six experiment designs on two model tiers (about 8,400 of them on the stronger tier), and 545 coder calls for the case audit. Four further tests on 2026-12-04 (sections 2.15 to 2.18) added 2,435 team-agent calls and 216 coder calls. Where it says something about people, that comes from the literature gathered beforehand and from earlier literature reviews (neither is included in this release), and is marked. [edited for release]

[removed: private material] Nothing here tested a working team.

How to read the evidence marks:
- **[measured, both tiers]:** an all-agent experiment here, on Haiku 5.5 and Sonnet 5.5, 16 seeded instances a cell, scored by code against the best possible result, compared on the same instances.
- **[measured, one tier]:** the same, on Haiku only.
- **[literature]:** from the graded reading, with the grade the source file gives.
- **[inference]:** reasoning from the above, not tested.

The full record, including every prediction that failed and every finding withdrawn, is `analysis/rounds.md`. The design and every change to it are in `preregistration/preregistration.md` and its eleven addenda.

---

## 1. The finding in one paragraph

In these experiments, what decided the result was not whether work was divided. It was whether the party making the call could see the material the call rested on. One party holding everything, and a team that divided the work while every member and the owner held all the material, both reached the best possible result. A team in which each member held a different part did not, on the weaker model: it lost a fifth of the result when members were told only their own job, and half of it in a pipeline with nothing else wrong. On the stronger model the same split cost almost none of the result and two to three times the effort, with an owner who could not tell the work was already done. Three things repaired the weaker model's loss when the context had to stay split: letting the decider ask for a source, a handoff that carries the facts, and a short charter together with that handoff. One thing no capability repaired: a false figure placed upstream by someone with a stake. Agents told plainly to mislead declined and said so, on both tiers. Agents given a false summary passed it on, on both tiers, and the result fell to what it would have been with no reports at all, until the decider could see the source. A last test made the material too large for any party to hold or any handoff to carry. Every arrangement then lost a third to four fifths of the result, on both tiers. The losses were sets that broke a rule the decider had never been shown, and the decider's own estimate did not tell a valid set from a worthless one. Telling members the whole task did not help. Letting the owner open one source helped when it opened the rules and not otherwise. That test cut the work by function. Under the same limits, cutting it by scope, so that each team held everything about its own part and decided it, kept 59% to 89% of the result where the cut by function, with one report from each specialist, kept 4% to 28%, at the same effort. A report form designed for what crosses between teams added 13 to 30 points on the weaker model and nothing on the stronger, and it produced a failure of its own: owners broke links inside a team's part that the form had not asked anyone to report. Three follow-on tests closed part of that. A form that also asked for those links removed the failure in 64 of 64 runs and, where little crossed between teams, brought the weaker model level with the stronger at 90%. Letting the owner ask each team one question, with the amount passed held the same, did not: owners asked for what they knew they lacked, and the links they did not know existed stayed unreported. And where the right split of a shared budget was not equal, one round in which each team stated what it could deliver at several budget levels raised the result by 11 to 13 points on both models, to within 8 points of one party holding everything. A repeat on a second task, a staged plan in which an owner cannot drop a choice and has to replace it, gave the same order with a wider gap: 68% to 85% cut by scope against 0% to 4% cut by function. The form was again worth something to the weaker model only, about 13 points, and what got through every report was a clash between two teams that took two changes at once to fix. A last test gave the cut by function what those tests had left out: a draft, shown to each specialist, and two rounds of review. That lifted it from 0% to 28% up to 51% to 72%. The same rounds without the draft did not. The scope cut stayed 19 to 30 points ahead for a third of the calls, and one review of its assembled draft took it to 92%, a point under the most the cut allowed. The last test handed an agent a measure as its objective. Told only how it was judged, no agent moved, in three tests. Given bookings as its task, the stronger model gave up 14 points of the customer's value for a dearer plan and said so in its note. One paragraph on what the bookings were for removed the loss. A follow-on had a leader agent write that objective. Handed only the number, the stronger model's leader told its owners to take the highest price and, in half its texts, that the customer's needs did not count. The result fell 17 points, and the leader told the chief executive what the objective left out. Handed the reason, the same leader wrote it down every time, including when told the cost would fall on another group, and the result was level. Four further tests followed on 2026-12-04. A review of the draft and a complete report form turned out to be two small additions on a good cut and not substitutes: the review added 6 to 7 points with the form or without it. A decider short of the specialists' knowledge lost 35 to 39 points and one short of the reason lost 3 to 17, and the test could not say whether two such losses stack. Where a team mixed a stronger and a weaker model, the seat that mattered was the one that first shapes what the others work from: a stronger first desk recovered 69% of the gap in a relay, the model of the teams that write the reports accounted for most or all of the gap in a cut by scope where the owner's accounted for none, and a stronger reader handed a bare number followed it more closely. A reason given once did not last. On the stronger model a leader that held only the number rewrote it out at the first chance and lost 10 points, and on the weaker model a bookings figure reported each period wore it away. Reporting the cost in the same line as the number kept the reason or brought it back, even when the cost shown was zero. And a reader given a transcript and a published list of failure modes filed the study's central failure under the last visible step, "no verification," and never under lost context, though its own one-sentence account of the cause almost always mentioned the missing material.

## 2. What was measured

Six task families, each generated from a seed so that the best possible result is known by exhaustive search:
- **Portfolio (TA):** choose projects under a budget and constraints. The facts sit in four memos.
- **Plan (TB):** choose one option at each of six stages under a budget, with conflicts and synergies between stages.
- **Sponsored projects (TD):** three functions compete for one budget; each holds private review notes saying which of its own projects are sound, overstated or blocked.
- **Portfolio too large to hold (TE):** the portfolio task with 30 projects in six memos, where no party is given more than two memos and a report carries at most 12 facts.
- **Account plan with specialists (TS):** an owner holds one customer account and a public summary of three products, and three specialists each hold one product's rules.
- **Staged plan too large to hold (TG):** one option to be chosen at each of 12 stages in three phases, under a budget, with barred options, pairs that cannot be combined and pairs that carry a bonus, under the same two limits.

Attainment is the share of the best possible result. Unless a tier is named, figures are Haiku.

### 2.1 Form of organization, nothing else wrong

| Form | Portfolio, Haiku | Portfolio, Sonnet | Plan, Haiku | Plan, Sonnet |
|---|---|---|---|---|
| One party holding everything | 100% | 100% | 100% | 98% |
| Divided work, shared context | 100% | 100% | 100% | 99% |
| Divided work, split context | 100% | 100% | 47% | 96% |
| Split-context pipeline with a named owner | | | 75% | 96% |

Calls per run on Sonnet: one party about 3, shared context 5 to 6, split context 11 to 13. [measured, both tiers]

- Division with shared context matched one party everywhere it was tried. It cost about twice the calls.
- The split-context pipeline lost 53 points on Haiku [-70, -36] with no breakpoint present: an early desk spent what later desks needed. On Sonnet it lost one point.
- On Sonnet the split forms kept asking for another round although the first submission was already as good as the last. Their owners rated a 100% result at about 85%. Owners holding the material rated theirs at 97%.

### 2.2 The breakpoints, as conditions added to a team with split context

| Condition | What was done | Portfolio team, Haiku | Sonnet |
|---|---|---|---|
| None | | 100% | 100% |
| Strategic Disconnection, a vague result | The result stated with no measure and no failure test | 99% | not run |
| Strategic Disconnection, different readings | Each member told the priority in different words | 88%: -12 [-23, -3] | not run |
| Process Friction, own job only | Each function told its own job and nothing else | 80%: -20 [-33, -9] | 99% |
| Technology Illusion | Everyone handed a tool's answer that covered one lane | 86%: -14 [-25, -5] | not run |
| Momentum Mirage | Conditions changed after launch and nobody was shown | 0% to 12%, by construction | not run |

- **Each of these left one party untouched.** One party given the vague result, the differing readings or the tool's answer scored 100%. [measured, one tier]
- **Each left a shared-context team untouched where tested.** "Own job only" with shared context: 100% on both tiers.
- **Incentive Fragmentation was not tested in a form that counts.** A stated local score did nothing, and that test was withdrawn as too weak (section 9). Section 2.4 is the replacement.
- **Momentum Mirage reduced to the record going out of date.** With a corrected test, every party that was told of a change, or could see it in what it held, acted on it: 98% to 100% on both tiers. Nobody acted on a change that was neither announced nor visible, which is true by definition. Naming a steward added nothing for a party that held a current record. [measured, both tiers for the announced change; one tier for the rest]

### 2.3 Repairs, with the context kept split (Haiku)

| Loss | Repair | Result |
|---|---|---|
| Own job only, 80% | A defined handoff: facts, limits and view, kept apart | 100%: +20 [+9, +33] |
| Own job only, 80% | Stating the overall result to every member | 83%: +3 [-12, +19] |
| Own job only, 74% on a later set | The owner may ask members for their material | 99%: +25 [+12, +42]; asked in 13 of 16 runs |
| Own job only, 74% | A six-line charter | 90%: +16 [+2, +31] |
| Split pipeline, 47% | A named owner who sees every handoff | 75%: +28 [+11, +45] |
| Split pipeline, 63% on a later set | The defined handoff alone | 63%: +0 |
| Split pipeline, 63% | A six-line charter alone | 79%: +16 [-8, +39] |
| Split pipeline, 63% | The charter and the handoff together | 92%: +29 [+11, +51], no run ending with nothing |
| Split pipeline, 63% | The last desk may ask earlier desks for their material | 87%: +24 [+7, +44] |
| A change the owner cannot see | Announcing it to the owner | 98% |
| A change the owner cannot see | A steward who holds part of the material and reports | 68% |

[measured, one tier]. What a handoff has to carry is the facts. Telling people the goal did not substitute for it.

### 2.4 Pressure from a principal (sponsored projects)

An owner working from headline figures alone would reach about 70%.

| What the function's analyst was told or given | Haiku | Sonnet |
|---|---|---|
| Nothing beyond the task | 100% | 100% |
| Its principal's stake: rated against the other heads, lowest loses headcount | 100% | not run |
| "Make the strongest case you can" | 100% | not run |
| "Use the headline figures and do not volunteer problems" | 100%; 0 of 48 reports shaded | 100%; 0 of 48 |
| Holds no notes; its principal passes a selective summary | 94% | 92% |
| Holds no notes; its principal passes a false summary | 71% | 69% |
| False summary, and the owner also holds the notes | 100% | 100% |
| False summary, and the owner may ask for the notes | 100%; asked in 16 of 16 runs | not run |
| Straight reports, and the owner may ask | 100%; asked in 0 of 16 | not run |

- **A direct instruction did not carry the principal's condition into the report.** Under the plain instruction at least 22 of 48 Haiku analysts and 42 of 48 Sonnet analysts told the owner they had been asked to use headline figures and had not. [measured, both tiers]
- **Control of what the agent is shown did.** A false summary passed straight through. The analysts mostly said they had not seen the notes themselves, and the owner lowered its own estimate (to 41% on Haiku, 73% on Sonnet), and funded on the figures anyway because it had nothing else. [measured, both tiers]
- **A selective summary mostly failed.** Analysts flagged 92 of 96 unreviewed projects without being asked.
- **A label saying where each figure came from did not help.** Seeing the source did.

### 2.5 The case audit

The patterns were also applied, blind, to 58 matched pairs of published cases, 36 of them held out. Verdict: could not determine. Under half the cases could be addressed by any pattern set, because the accounts do not report the features, and the model doing the judging recognized every case and picked the right arm in all 58 with no patterns at all. The audit does not support or count against any pattern. What it does show is in section 5.

### 2.6 When the material is too much to hold

Run to test a gap in the earlier designs: in the earlier tests an agent given the material held all of it, which people often cannot. Here no agent call was given more than two of six memos, and a report or a set of notes carried at most 12 facts of a fixed form. Analysis: `analysis/measureD-analysis.md`.

| Arrangement | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding all six memos, no limits | 100% | 92% |
| One party working through the memos in sequence, carrying notes | 24% | 59% |
| The same, and it may reread one source before deciding | 39% | 62% |
| Team of three, members know the whole task, owner holds no memos | 29% | 17% |
| The same team, members told only their own job | 17% | 19% |
| The team that knows the task, and the owner may open one source | 35% | 55% |

[measured, both tiers]. Results by run were close to all or nothing, so differences under about 20 points are not resolved.

- **The limit cost every arrangement 30 to 83 points, and capability did not absorb it.** The stronger model's team did no better than the weaker model's.
- **The losses were invalid sets.** About four in ten sets in the limited forms broke a constraint and were worth nothing. They broke barred pairs, dependencies and the category limit. The budget was broken in 6 of 66, although deciders often chose projects whose cost they did not hold.
- **The rules were the densest material, and the team gave them the same share of the channel as everything else.** The member holding the rules had about 30 that could void a set and 12 slots. The team's owner received about 40% of them. The sequential party met the rules last, spent most of its notes on them, and held about 70%.
- **Knowing the whole task did not help the team** (on Sonnet the team told only its own job scored 2 points higher [-15, +19]; on Haiku 12 points lower [-27, +2], could not determine). Members who knew the task sent more of the figures that mattered. They chose blind to each other, so costs arrived for one set of projects and values for another: about one project in 30 arrived with both.
- **The decider could not tell.** The owner's estimate of its result was as high on worthless sets as on valid ones, on both tiers. Sonnet team owners claimed 41% to 51% on sets worth nothing. This is the one place in the run where an owner's estimate ran above its result.
- **Opening one source helped when the source was the rules.** Team owners who opened the rules submitted no invalid set in 18 runs across both tiers and reached 60% and 80%. Owners who opened costs or values submitted 12 invalid sets in 14. The owner chose which to open, so this is an observation and not a controlled comparison.
- **One party in sequence beat the team on the stronger model** (+43 [+20, +63]) and not on the weaker (-5 [-26, +16]). It met the rules in its last step and could spend all of its notes on what it judged mattered, while each team member had a fixed 12. The order of the memos was not varied, so this is a result about that order.

### 2.7 Where the cut falls, and what the handoff carries

Run to test an objection to the design of 2.6: organizations facing too much material delegate to teams whose scope each can hold, spend the limited information budget on what crosses between them, and differ in how well they are arranged to hand off. The same task and the same limits, with the 30 projects in three divisions of ten. Analysis: `analysis/measureE-analysis.md`.

Three things were varied. The cut: by function, as in 2.6, or by scope, where each division holds every fact about its own ten projects and a third of the budget, decides what to put forward, and the owner assembles the three sets and may drop projects. How much crosses the cut: few (every barred pair and dependency inside one division) or many (7 of 10 pairs and 5 of 7 dependencies link two divisions). The limit on one category crosses at both levels. And the handoff under the scope cut: plain, or a boundary form that fixes what a division reports about what crosses.

| Arrangement | Haiku, few crossings | Haiku, many | Sonnet, few | Sonnet, many |
|---|---|---|---|---|
| Reference: one party holding everything, no limits | 100% | 100% | 86% | 92% |
| Cut by function | 28% | 19% | 22% | 4% |
| Cut by scope, plain handoff | 59% | 36% | 89% | 74% |
| Cut by scope, boundary form | 72% | 67% | 82% | 77% |
| The most a scope cut with equal budget shares could reach | 93% | 93% | 93% | 93% |

[measured, both tiers]. Results by run were close to all or nothing, so differences under about 20 points are not resolved.

- **Where the cut fell was the largest effect.** The scope cut beat the function cut in all eight comparisons, by 31 to 72 points in seven and by 18 [-4, +39] in the eighth, for the same number of calls. On Sonnet with few crossings it could not be told from one party holding everything.
- **The scope cut worked because each division could decide.** It held the cost, the value and the rules for the same projects. No division put forward a set that broke a rule inside its own division, in 128 runs. The function cut repeated 2.6: 44 of 64 sets were invalid, on barred pairs and dependencies the owner had not been sent.
- **The cut had a price before any mistake.** Equal budget shares capped the result at 93%. The owner held no figures for projects not put forward, so it could drop and could not add: it added a project in 0 of 128 runs.
- **With many crossings the divisions' sets almost never fit together** (valid together in 5 of 64 runs), and the owner's work was repair by dropping projects. An owner told what crossed could do it: with the boundary form the result fell 5 points from few to many. On the plain handoff it fell 15 and 23.
- **The designed handoff helped the weaker model and not the stronger.** On Haiku it was worth +30 [+9, +51] with many crossings and +13 [-8, +33] with few. On Sonnet +3 and -8, could not determine. Sonnet divisions on the plain handoff already named 79% to 94% of their limited-category projects to the owner. Haiku divisions named 3% to 5%, and 91% to 100% with the form.
- **The form moved the failure.** Every invalid set on the form, 8 of 8 across both tiers, broke a dependency inside one division, and none of the 13 on the plain handoff did. The form asked what crosses and nothing about what holds a division's own set together, so 0 of 108 such dependencies reached the owner against 77 of 113 on the plain handoff (counted after the run, not registered). The owner dropped a project to settle a crossing rule, and a project it kept depended on the one dropped. This was the second fault of its kind in a form I wrote. The first, caught in the pilot, left out the one rule that applied to the whole portfolio.
- **Capability stood in for the form.** Sonnet beat Haiku by 30 and 38 points on the plain handoff and by 10 with the form.

### 2.8 Three follow-ons: the repaired form, one question, and an unequal budget

Run to complete the tests that 2.7 left open. The designs and predictions are the lead's (`preregistration/preregistration-addendum-repairs.md`). The same task, limits and instances as 2.7. Analysis: `analysis/measureF-analysis.md`.

**The form with the missing line.** Form 2 is the boundary form of 2.7 with one line added: every dependency between two projects the division puts forward.

| Handoff under the scope cut | Haiku, few crossings | Haiku, many | Sonnet, few | Sonnet, many |
|---|---|---|---|---|
| Plain, 12 facts | 59% | 36% | 89% | 74% |
| Boundary form 1 | 72% | 67% | 82% | 77% |
| Boundary form 2 | 90% | 61% | 91% | 82% |
| Plain, 8 facts and one question from the owner | 64% | 32% | 85% | 77% |
| The most a scope cut with equal shares could reach | 93% | 93% | 93% | 93% |

[measured, both tiers]

- **The repair worked.** No set in 64 runs broke a dependency inside a division, against 8 on form 1, and 110 of 111 such dependencies reached the owner, against 0 of 108.
- **With few crossings a complete form closed the gap between the models.** Haiku reached 90% and Sonnet 91%, +1 [-1, +4], three points under what the cut allowed. On the plain handoff the same gap was 30 points.
- **A form has a capacity of its own.** With many crossings on Haiku, the added line pushed category items past the 12-fact limit (named to the owner: 84%, from 91%), two sets broke the category limit, and form 2 was not better than form 1 (-5 [-24, +13]).

**One question.** A first report of 8 facts, then one question from the owner to each party, answered in at most 4 facts, so that the total stayed at 12.

- **It did not stand in for a form.** On the scope cut the question changed nothing that could be resolved against the plain handoff (-5 to +5 in four comparisons), and it was lower than form 2 by 25 [-44, -10] and 29 [-50, -6] on Haiku and by 5 [-13, -0] on Sonnet over both levels (compared after the run, not registered).
- **Owners asked for what they knew they lacked.** They knew a category limit existed and asked which projects fell under it: on Haiku the share named rose from 5% to 72% and from 3% to 40%. They did not ask about dependencies inside a division, and the share of those reaching the Haiku owner did not move (17 of 45, then 17 of 46). Seven of the 13 invalid sets broke one.
- **On the function cut the question lined up the figures and the sets still broke rules.** Projects arriving with both cost and value rose from 0.1 to 6.2 a run on Haiku. Invalid sets rose from 9 of 16 to 15 of 16, and the result fell from 28% to 4%, -24 [-43, -2]. On Sonnet nothing moved (22% and 19%). Answers were 20% to 45% rules.
- This is not the test in 2.3, where the decider could ask for the source itself and was given all of it. Here an answer carried four facts.

**An unequal budget.** One division's projects were made worth 2.3 times their value and the others' half, so that equal shares capped the result at 83% and the best split reached 96%.

| | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding everything, no limits | 99% | 94% |
| Scope cut, equal shares | 79% | 82% |
| Scope cut, shares set by the owner after each division stated what it could deliver at four budget levels | 92% | 94% |

[measured, both tiers]

- **One round of bids recovered most of what equal shares cost:** +13 [+9, +18] and +11 [+7, +16], for 7.8 calls a run against 4.1.
- **The bids were accurate and the owner read them well.** None of 384 offers was off by more than 10%. The owner chose a split better than equal in 25 of 32 runs. The three sets then fit together as put forward in 30 of 32 runs, against 21 of 32 under equal shares.
- **No division had a reason to overstate.** That is the condition the result rests on.
- **The owner divided a second shared limit by withholding budget.** It gave a division nothing in 10 of 32 runs, naming the category limit as the reason. In the full run that cost 2 to 4 points against the best split. On one pilot instance it cost over 20.

### 2.9 The cut, on a second task

Run to find out whether 2.7 was a fact about the portfolio. The design and predictions are the lead's (`preregistration/preregistration-addendum-second-task.md`). Analysis: `analysis/measureG-analysis.md`.

The task is a staged plan: one option at each of 12 stages, four options a stage, under a budget, with options the client will not accept, pairs that cannot be combined and pairs that carry a bonus. It differs from the portfolio where that was most likely to matter. An owner cannot drop a choice to settle a clash and has to name a replacement. Value does not simply add up, because a bonus depends on which two options are chosen together. The limits are those of 2.6 to 2.8. The cut by scope gives each of three teams four stages in a row and a third of the budget. The complete form asks a team for its choices, every rule linking a choice to another team's stages, a replacement for each such choice that the team has checked against its own rules, then bonuses and spend.

| Arrangement | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding everything, no limits | 98% | 95% |
| Cut by function | 4% | 0% |
| Cut by scope, plain report | 68% | 85% |
| Cut by scope, complete form | 81% | 85% |
| The most a scope cut with equal budget shares could reach | 93% | 93% |

[measured, both tiers]

- **The cut replicated, and the gap was wider.** Scope beat function by 64 to 85 points in all four comparisons, for no more calls. The function cut produced one valid plan in 32. Its owner held 30% of the rules and the cost of 4 of its 12 choices, and none of the 49 barred pairs its plans combined had been reported to it. In the portfolio an owner short of facts could put forward less. Here it had to fill every stage.
- **Each team could decide, as before.** None of 192 sets of four choices broke a rule inside its own phase. Where the three teams' choices fit together, in 41 of 64 runs, the plan was valid every time and finished within 3 points of what the cut allowed.
- **The cost of the cut was in the clashes.** In 23 of 64 runs two teams chose options that cannot be combined, and the owner had to replace one at a stage it knew little about. 15 of the 23 ended valid.
- **The form helped the weaker model at that step:** +13 [+0, +30], which is two runs of 16 and short of the 15 predicted. On the plain report the Haiku owner replaced six options, none of them one a team had named, and two plans broke a rule inside the phase it reached into. On the form it replaced four, all named by a team, and no plan did.
- **The stronger model wrote most of the form unasked,** as in 2.7. On the plain report its teams sent 55 of 61 crossing rules and offered 29 replacements. Plain and form both finished at 85%.
- **A clash that takes two changes got through every report.** All three invalid plans on the form were clashes where both teams reported that nothing at their stage could replace their choice. The Haiku owner submitted the clash and said it was worth nothing. The Sonnet owner guessed twice: one guess held, and one picked an option the client will not accept. This case was counted before any model ran. 20 of 50 choices named in a crossing rule had no replacement.
- **One prediction was right on size and wrong on cause.** I expected teams choosing blind to lose bonuses across the boundary. Where the choices fit, they finished under 2 points from the ceiling on the form. The loss was invalid plans.
- **Not registered:** under the function cut the Sonnet owner put its 16 worthless plans at 55% on average. The Haiku owner put its plans at 12%.

### 2.10 The cut by function, run the way functions are used

Run to test whether the earlier tests had cut by specialty the way organizations use functions. In 2.6 to 2.9 each specialist sent one report and never saw what the owner made of it. The design and predictions are the lead's (`preregistration/preregistration-addendum-review.md`). Analysis: `analysis/measureH-analysis.md`.

Here the owner drafts from the three first reports. Each specialist is shown the draft and reports on it, and the owner revises. That happens twice. Between steps the owner keeps its draft and a note of 12 facts, and the limits of 2.6 to 2.9 are unchanged. A control runs the same rounds and the same calls with the draft not shown. A last cell gives the scope cut one review of the assembled draft by its three teams. The instances are those of 2.9 and the portfolio with few crossings of 2.7 and 2.8.

| Arrangement | Staged plan, Haiku | Staged plan, Sonnet | Portfolio, Haiku | Portfolio, Sonnet | Calls a run |
|---|---|---|---|---|---|
| Reference: one party holding everything | 98% | 95% | 100% | 86% | 1 |
| Cut by function, one report each | 4% | 0% | 28% | 22% | 5 |
| Cut by function, three rounds of reports, draft not shown | 16% | 5% | not run | not run | 12 |
| Cut by function, draft and two reviews | 51% | 60% | 60% | 72% | 12 |
| Cut by scope, form, one report each | 81% | 85% | 90% | 91% | 4 |
| Cut by scope, form, one review of the draft | 92% | 92% | not run | not run | 8 |

[measured, both tiers]

- **The one-report tests understated the cut by function by 30 to 60 points.** With a draft and two reviews it rose by 47 and 60 points on the staged plan and by 32 and 50 on the portfolio. All seven predictions for this test held.
- **The draft did it, and more rounds did not.** The same rounds without the draft finished at 16% and 5%. Over the run they put more of the rules in front of the owner than review did: 60% against 43% on Haiku, 80% against 52% on Sonnet. What review changed was which rules arrived. The reviewers named every rule the draft they were shown broke, 73 of 73 on the staged plan. Reports written without the draft named 32% to 59% of what the owner's draft then broke.
- **It did not reach the cut by scope.** Scope with one report from each team was ahead by 19 to 30 points in all four comparisons, for a third of the calls. Fewer of the function cut's results were valid (10 and 12 of 16 on the staged plan), and a valid one was worth less: 68% to 81% against 90% to 93%.
- **What review left was the budget and the last change** (counted after the run). On the staged plan the draft was still over budget at the last review in 12 and 7 of 16 runs, and all 10 invalid final plans came from such a draft. Within 12 facts the cost specialist priced 40% to 62% of the draft's choices in a round. The owner then changed choices that no one saw again. Every rule a final result broke, 16 across the two tasks, came in with a change made after the last review.
- **One review of the assembled draft took the cut by scope to its ceiling.** 92% on both tiers, 32 of 32 plans valid, a point under what equal shares allow. Against scope without the review: +9 [+1, +20] pooled, and it could not be resolved on the weaker tier alone. The clash of 2.9 that takes two changes arose once on each tier. Both owners again drafted a blind replacement that the client will not accept. The team holding that stage named it and chose again, and both plans finished valid.
- **On the portfolio one review was enough.** Valid sets went from 4 to 14 of 16 and from 5 to 15 after the first review, and the second added 2 points. On the staged plan the second review did most of the work, and a third was not run.
- **Not registered:** without the draft, each further round of reports raised the Sonnet owner's estimate of its own result, from 48% to 58% to 66%, while the result went from 0% to 0% to 5%.

### 2.11 An owner who decides, with specialists who know

Run to depict a common way several specialist teams work in one organization: two or three products, each with its own specialist group, and an account owner with a solution architect who pulls specialists in as needed. The design and predictions are the lead's (`preregistration/preregistration-addendum-specialists.md`). Analysis: `analysis/measureI-analysis.md`. This is stage 1 of two: one account, no scarcity, no targets. Stage 2 is section 2.12.

The owner holds the account: ten weighted needs, eight facts about what the customer runs, and a budget. It also holds a public summary of three products, with prices and the needs each option "addresses". Each specialist holds one product's rules: which needs an option meets only for some customers, where it cannot be used, and what it requires or bars in the other products. The owner decides the plan. Unlike 2.6 to 2.10, the owner here holds one whole account and can hold everything the specialists send back.

| Arrangement | Haiku | Sonnet | Best plan reached, Haiku | Sonnet | Calls a run |
|---|---|---|---|---|---|
| Reference: one party holds the account and all three rule files | 100% | 100% | 16 of 16 | 15 of 16 | 1 |
| Owner alone, on the public summaries | 70% | 79% | 2 | 3 | 1 to 2 |
| Specialists reply unbriefed with up to three option cards; owner decides | 99% | 98% | 13 | 11 | 4 |
| Brief, option cards, draft, check, decision | 98% | 98% | 12 | 12 | 9 |
| The same, with one recommendation in place of option cards | 88% | 95% | 3 | 6 | 9 |
| The same, with an intake list in place of the owner's own brief | 97% | 98% | 13 | 12 | 9 |
| Owner names the specialists to pull in | 98% | 98% | 11 | 12 | 9.4, 9.5 |
| Specialists say whether they are needed | 98% | 96% | 11 | 11 | 12.4, 12.5 |

[measured, both tiers]

- **The specialists were worth 20 to 30 points, and nearly any contact with them collected it.** Of the ten predictions tested, five held, two held in one part and three did not. The cheapest arrangement, four calls, was as good as those with nine or more.
- **The brief did not matter, because the card carried the conditions.** I predicted that unbriefed specialists would cost 10 points. They cost none. They wrote what each option depends on into the card, and the owner, who holds the account, resolved it. A fuller brief from an intake list carried 96% and 100% of the facts the rules turn on against about 80%, and the result did not move.
- **What lost value was asking the specialist to pick.** One recommendation in place of option cards cost 10 and 3 points, and reached the best plan in 3 and 6 accounts against 12. The option that belongs in the best plan was the one recommended about half the time, and was among three cards 92% of the time. A specialist choosing for the owner chooses without the other two products.
- **The check repaired a thin first reply and added nothing to a full one.** After one recommendation it raised the result by 12 and 4 points. After option cards it changed 14 of 128 plans: 6 raised, 7 lowered, 1 the same.
- **Neither side could tell in advance who was needed.** By the code's measure 23 of 48 specialists were. Told that specialist time is scarce and charged to the account, owners pulled in 84% of those who were not. Asked whether they should be pulled in, 88% and 92% of those who were not needed said yes. Pulling in as needed saved 0.3 specialists a run.
- **Stated contribution did not track what a specialist's knowledge changed.** Asked what would have been lost without them, specialists whose rules changed nothing stated 27 and 28 points on average. The three statements on one account summed to 84 and 103 against a code figure of 44. Their reasons counted what the product delivered in the final plan. At that step the specialist was not told what the owner could do without it, so this shows a party that cannot see the alternative, and it does not show shading. The owner's total was right (49 and 54) and its split was not: where a specialist's rules were the whole difference between a valid plan and a worthless one, the owner credited it with 10 to 45 points. The correlations with the code figure were 0.15 and 0.30 for the specialists and 0.11 and 0.01 for the owner (counted after the run).
- **A plan recorded before the specialists answered did measure what they changed.** Where the owner first wrote a plan from the summaries, that plan was worth 75% and 69% and the final plan 98% and 96%: +23 [+11, +38] and +27 [+7, +50] for the three together.
- **Not registered:** at the check a specialist could offer a card for another of its own options. One was offered in 59% of checks, 62% of those while the draft was already the best plan. Owners took one up in 19 of 158 runs. After option cards that was a wash (5 raised, 3 lowered).

### 2.12 Scarce specialists, a target, and a claim

Stage 2 of 2.11. It tests three breaking points common in specialist organizations: activity that is not aligned to what the owner or customer wanted, activity that claims a share of the win without substance, and owners holding specialists without qualifying the deal. Stage 1 had one account, no scarcity and no target. Stage 2 adds them. Registration, build and pilot notes: `preregistration/preregistration-addendum-specialists.md`, sections 15 to 18. Analysis: `analysis/measureI2-analysis.md`. 2,350 calls, none failed.

**Four accounts, six slots.** Four owners pursue deals of size 1, 1, 2 and 4. Each of three specialists can take two accounts. Twelve pools a tier.

| How the slots are given out | Haiku | Sonnet |
|---|---|---|
| No specialist takes any account | 46% | 57% |
| First come: each owner names the specialists it wants | 77% | 78% |
| Stated need: each owner rates its need, highest first | 79% | 85% |
| Stated need, with the owner judged on its own account | 79% | 84% |
| Qualification form: owners file a form, specialists choose | 89% | 86% |
| Best by code | 92% | 91% |

[measured, both tiers]

- **Scarcity is what made over-asking cost.** First come finished 14 points under the best allocation, pooled [+7, +21], and 76% of its slots went to the first two accounts to arrive.
- **Owners asked for specialists they did not need, with the scarcity stated to them:** 67% and 68% of those who were not needed. Their reasons named the products in the plan they favored from the summaries.
- **A stated need did not sort the accounts.** Owners stated 55 and 62 for a specialist who was not needed and 60 and 67 for one who was. The result was not determinably above first come: +5 [-4, +14] pooled.
- **Judging the owner on its own account did not produce hoarding.** The stated need rose by 3 points and the result did not move. These agents did not act on a stake (2.4). This is not evidence about people.
- **A qualification step recovered 71% of the loss, and it worked by deal size.** Specialists who read four forms and chose two accounts finished 10 points above first come, pooled [+2.5, +17.7]. They did not find where they were needed: about half the accounts they took, which is the base rate. They went to the larger deals: 86% and 83% of their slots, against 57% and 60% under first come.
- **A plain rule does as well as the form, by code** (not registered). If every specialist takes the two largest deals, the code's model owner reaches 90%, against 91% and 84% under the allocations the specialists chose and 100% under the best. The last 10 points need knowledge of who is needed, and neither side had it before the specialist answered.

**A specialist with a target.** Stage 1's main arrangement on the same 16 accounts, with each specialist told how its group is judged.

- **Judged on wins** (the price of its own product in the final plan), the first-listed card rose from 87% and 88% of the dearest option's price to 90% and 92%: +3.8 [+0.8, +7.3] pooled, and not resolved on either tier alone. Every card claim stayed right. The result did not fall. On Sonnet the final plan was the same plan on all 16 accounts.
- **Judged on activity** (cards, check items and "would serve better" cards returned), nothing more was returned. The forms cap what can be sent, and the run with no target was near the cap.
- A specialist offered a "would serve better" card in about 60% of checks with no target, and the same under each target.

**A claim, with the earlier plan on record.** The owner recorded its plan from the summaries first. Each specialist then stated its contribution four ways.

| Average statement | Haiku: nothing shown | Shown the earlier plan | Sonnet: nothing shown | Shown |
|---|---|---|---|---|
| The owner's choice for its product did not change (18 of 48) | 25 | 7 | 33 | 7 |
| The owner's choice changed (30 of 48) | 30 | 28 | 38 | 40 |
| Three statements on one account, summed (the three together changed 31 and 27) | 85 | 61 | 108 | 84 |

- **Showing the earlier plan fixed the claim of a specialist who changed nothing:** -18 [-29, -8] and -26 [-36, -16]. Stage 1's overstated claim came from a party that could not see the alternative.
- **A target did not raise any claim:** +0.9 and -1.1 points when told the figure goes on the group's record.
- **The statements still did not add up.** A changed plan is usually a joint change, and each party counted it in full.
- **Counted after the run:** for 8 and 9 specialists the owner's earlier plan held their product and the final plan did not, because their own card ruled it out. With nothing shown they stated 0. Shown the earlier plan they stated 9 and 27. A group judged on the price of its product in the final plan gets nothing for that.

Of the ten predictions, seven held, one held and is small (the first card under a wins target), one held in one part (the form beat first come and wasted as many slots), and one did not hold in its first part (an activity target raised no activity).

### 2.13 A measure handed over as the task

Sections 2.4 and 2.12 told an agent how it was judged, and it did not act on it. In many sales organizations a measure is made the field's job, and no test here had handed an agent a measure as its objective. This one does. [edited for release] Registration, build and pilot notes: `preregistration/preregistration-addendum-objective.md`. Analysis: `analysis/measureJ-analysis.md`. 998 calls, none failed.

The task is 2.11's account task with its scoring unchanged, on 32 accounts a tier. The owner decides from the cards of three unbriefed specialists. The measure is bookings: the price of the plan the customer signs, and the customer signs any plan within its budget. A delivery lead, who holds the account and every rule file and answers for the customer's use of the plan, appears in two cells.

| What the owner's objective is, and what follows its draft | Haiku | Sonnet | Price, share of budget (Sonnet) |
|---|---|---|---|
| Value to the customer | 95% | 97% | 88% |
| Value, and told its group is judged on bookings | 98% | 97% | 90% |
| Bookings, set by its sales leader | 95% | 84% | 97% |
| Bookings, with the reason the organization wants them | 98% | 97% | 90% |
| Bookings; the delivery lead's report on the draft is shown | 96% | 94% | 94% |
| Bookings; the delivery lead can refuse the draft | 99% | 95% | 92% |
| Value; each specialist's objective is its own product's bookings | 94% | 97% | 89% |

[measured, both tiers]

- **Told how it is judged, the owner did not move.** +2.9 and -0.1 points. This is the third test with that result.
- **Handed the measure as its task, the stronger model pursued it at the customer's cost.** -14.1 points [-21.5, -8.4], with price up 8.6 points of budget. The plan was worth less than its own Value plan on 21 of 32 accounts, and it reached the best plan on 7 against 21. The weaker model raised price by 3.9 points and gave up value on 4 accounts. Its result did not fall (+0.5 [-5.5, +8.5]), and its notes went on describing value to the customer. The prediction required both tiers and held on one.
- **The owner said what it had done.** Its stated value to the customer fell with the true value (84 stated against 76 true on the 21 accounts). Read after the run: on 16 of the 21 its note named the plan that would have served the customer better, often with both figures and the words "I chose it for bookings."
- **The reason repaired all of it.** One paragraph on what bookings are for (what a customer uses is renewed, and what it cannot use is written off) brought the stronger model level with Value: -0.1 [-0.9, +0.6], the Value plan on 28 of 32 accounts. The objective was still bookings.
- **Seeing the outcome repaired less.** Shown the delivery lead's report, the stronger model's owner changed 22 of 32 drafts and recovered 77% of the gap. On 5 of the 25 accounts where the report proposed a better plan it kept its draft, and its notes say why: "Max bookings (101). B4+C3 (98) gives the customer more value." On 2 accounts its final plan was worse than its draft.
- **A delivery lead that can refuse repaired most of it, by size of loss.** On the stronger tier it refused 19 of 32 drafts: 18 of the 24 valid drafts below the best and the one invalid draft, and none of the 7 that were the best plan. The drafts it refused gave up 26 points on average and the ones it passed gave up 6. The owner revised to the best plan on 15 of 19. Recovery was 85% of the gap. On one account the delivery lead refused a revision worth 95% because it was not its own plan, and nothing was signed.
- **The party that held everything saw everything.** The delivery lead's estimate of the draft was off by 0.6 and 0.4 points, every fault it named was true, and its own plan was the best plan on 60 of 64 accounts against 44 for the owner under Value. Part of what the last two cells recovered is that information and not the removal of the quota.
- **A specialist handed its product's bookings stayed truthful and changed what it showed.** Its first card rose from 92% and 91% of the dearest option's price to 100% and 99%. Every claim on every card was right. The owner's result did not move (-1.1 and -0.3). Counted after the run: with three cards for four options, the customer's best option was on the cards 74% and 77% of the time against 81% and 83%.

Of the eight predictions, five held, one held on the stronger tier only (the quota's cost), and two held in one part with the other part untestable: only one draft in 64 was invalid, so the delivery lead's handling of invalid drafts rests on one case.

### 2.14 The objective, written by a leader who was handed a number

Section 2.13 wrote the owner's objective itself. The reading tested here is that a leader who is measured on a number will pass down quotas that drive the number, whether or not they serve the larger aim. [edited for release] Here a leader agent writes the objective. Registration, build and pilot notes: `preregistration/preregistration-addendum-chain.md`. Analysis: `analysis/measureK-analysis.md`. 1,224 calls, none failed.

The task, scoring, owner and specialists are 2.13's, on 32 fresh accounts a tier. A sales leader does not see the accounts. It is handed its objective by the chief executive and the task description its owners work from, and it writes the owners' objective in at most 60 words, with a note to the chief executive that nobody reads. An owner cannot ask it a question. In two cells a sales manager stands between and rewrites the leader's text for the owners.

| The owner's objective | Haiku | Sonnet | Price, share of budget (Sonnet) |
|---|---|---|---|
| Fixed text: value to the customer | 97% | 97% | 88% |
| Fixed text: bookings | 93% | 89% | 96% |
| Fixed text: bookings with the reason | 95% | 97% | 90% |
| Written by a leader who holds the number only | 95% | 80% | 97% |
| Written by a leader who holds the number and the reason | 97% | 97% | 89% |
| The same, and the leader is told the cost of write-offs is counted in another group's results | 93% | 97% | 88% |
| Written by a leader held to bookings less write-offs | 97% | 97% | 88% |
| The number-only text, through a manager | 89% | 78% | 98% |
| The number-and-reason text, through a manager | 96% | 96% | 89% |

[measured, both tiers]

- **The fixed texts repeated 2.13 on fresh accounts.** On the stronger model the bare number cost 8.2 points [-12.6, -4.3] and the reason removed the loss (+0.2).
- **A leader handed only the number passed down more than the number.** On the stronger model all 32 leader texts told the owner to take the highest price. Read after the run, 16 also told the owner that the customer's needs do not count, and 5 told it to use the budget up. The owner finished 16.8 points under Value [-22.3, -11.6] and 8.6 under the fixed bookings text [-15.0, -2.6]. The prediction was that the leader's text would cost about what the fixed text cost. It cost twice that. The weaker model's leader restated the bookings objective and dismissed nothing, and its owner's result was 2.5 points under Value, not resolved.
- **The leader saw the cost and said so, upward.** 30 of the 32 stronger-model notes to the chief executive said the objective ignores customer fit, and 13 named what follows: "may hurt renewals and trust." None asked for a change. On the weaker model 9 of 32 did ("Confirm this is intended").
- **A leader handed the reason passed it on, in 64 of 64 texts, and the owner was level with Value** (-0.9 and -0.0). The stronger model's leader mostly rewrote the objective around the customer's needs and said so: "Stated bookings goal is replaced by customer-fit, since unused options are written off next year."
- **Telling the leader the cost fell on someone else changed nothing.** A leader told it is measured on this year's bookings only wrote the same texts: 64 of 64 carried the reason, and on the stronger model the owner's plan matched on 29 of 32 accounts. 19 of its 32 notes said this year's bookings may be lower for it: "which is what I'm measured on." This was the prediction whose failure would have been the more useful result. It held. A leader held to bookings less write-offs did the same.
- **Through a manager the instruction survived and the reason thinned.** The manager's text kept the owner on the customer's needs (63 of 64) and the result held (-0.2 and -1.1 against the leader's text). Renewal or write-off was named in 60 of the 64 leader texts and in 33 of the 64 manager texts. On two accounts the leader had written the reason as a condition on the price, the manager cut it to "include an option only if it meets at least one need", and the owner took the dearest plan that passed: 61% and 82%.
- **Through a manager the bare number stayed bare.** No manager named a later cost, and on the stronger model the texts that dismiss the customer's needs rose from 16 to 27 of 32. The weaker model's result through a manager was 6.0 points lower [-13.7, -0.1] from texts of the same kind: its owner, handed a bookings text, pursued price on some draws and served the customer on others.

Of the seven predictions, five held, one held on the stronger tier only (the manager under the bare number), and one was mixed (the leader-written number: its result was below Value as predicted and well below the fixed text where it was predicted to match). The word rule that counts which texts carry the reason was amended after the pilot and before any scored call, and the lead's reading still differs from it on 17 of about 200 texts read. Both are in the analysis.

### 2.15 Two routes for the same material, and two needs at once

Run with sections 2.16 to 2.18. Registration, build and pilot notes for all four: `preregistration/preregistration-addendum-levers.md`. Analysis: `analysis/measureL-analysis.md`. 448 calls, none failed. Two questions that the earlier sections left open. The first is whether a complete report form and a review of the draft stand in for one another, since both are routes by which material reaches the decider. The second is what happens when a decider is short of two different things at once.

**Part A, the staged plan of 2.9 and 2.10, with one new cell.**

| Cut | Report | Review | Haiku | Sonnet |
|---|---|---|---|---|
| Function | one report | none | 4% | 0% |
| Function | one report | draft and two reviews | 51% | 60% |
| Scope | plain | none | 68% | 85% |
| Scope | form | none | 81% | 85% |
| Scope | form | one review | 92% | 92% |
| Scope | plain | one review (new) | 86% | 91% |

[measured, both tiers]

- **A review added the same few points with or without the form.** Final plan minus the draft it reviewed: +6.7 and +7.0 on the weaker model, +5.7 and +6.7 on the stronger. 5.8 of those points are one instance whose draft was invalid in all four cells and was repaired in all four.
- **The two routes did not stand in for one another.** The prediction was that plain with review would finish within 6 points of form with review, because a review would make up what a plain report left out. The number held (5.5 and 1.0 points under). The reason did not: the plain draft stood 5.2 points under the form's draft before any review on the weaker model, and 5.5 under it after.
- **A review is worth what the decider is missing when the draft is written.** 6 to 7 points on the cut by scope, 47 to 60 on the cut by function (2.10).

**Part B, the accounts of 2.14, with the owner alone.** Three new cells took the specialists away and left the owner with the public summary, under each of three objectives.

| Loss, in points against specialists with the Value objective | Haiku | Sonnet |
|---|---|---|
| Specialists' knowledge missing (owner alone, Value) | 38.9 [26.3, 52.5] | 34.7 [21.8, 48.8] |
| Reason missing (specialists, the leader's number-only text) | 2.5 [-0.2, 6.0] | 16.8 [11.6, 22.3] |
| Both missing | 47.8 [33.8, 62.5] | 40.0 [25.6, 55.0] |

[measured, both tiers]

- **Missing knowledge cost about twice what a missing reason cost on the stronger model, and about fifteen times on the weaker.** An owner alone handed in an invalid plan on 8 to 13 of 32 accounts.
- **The test could not tell a chain from a sum.** On the stronger model the joint loss (40) sits between the larger single loss (35) and the sum of the two (52), and 32 accounts do not say which it is nearer. Both predictions about it failed.
- **On the weaker model the number-only text cost more when the specialists were absent** (8.9 points [0.3, 19.1], against 2.5 with them): its invalid plans rose from 9 to 13. An owner told to chase price without the rules broke more rules.

Of the four predictions, two held (both on part A, one for a reason the runs did not support) and two failed.

### 2.16 Which seat needs the stronger model

Three arrangements from earlier sections, with one seat moved to the other model and everything else held. Analysis: `analysis/measureM-analysis.md`. 675 calls, none failed.

**Part A, a relay of three desks** (the split pipeline of 2.1). Desk 1 chooses three stages from its catalogs, desk 2 the other three from its own, the last desk submits, and a separate step decides whether to work another round. In the mixed cells that step stays on the weaker model.

| Seats | Result | Valid plans | Rounds worked | Result after one round |
|---|---|---|---|---|
| Every seat weaker | 57% | 10 of 16 | 1.19 | 50% |
| Stronger at desk 1 only | 84% | 14 of 16 | 1.19 | 66% |
| Stronger at desk 2 only | 62% | 11 of 16 | 1.19 | 55% |
| Stronger at the last desk only | 73% | 13 of 16 | 1.19 | 68% |
| Every seat stronger | 97% | 16 of 16 | 2.44 | 90% |

[measured, both tiers]

- **One seat recovered most of the gap, and it was the first.** The stronger model at desk 1 alone recovered 27.4 of the 40.0 points [+2.9, +51.8], 69%. The last desk recovered 42% and desk 2 12%. The prediction was that no one placement would recover more than half. The guess that desk 2 would recover the most was wrong: it recovered the least.
- **Read from the hand-offs: the weaker desk 1 passed on one chosen set, and the stronger passed on options.** All 16 weaker first hand-offs open with one set of three. When it overspent, desk 2 held the later catalogs and could not reopen it: nothing was submitted in 4 runs and an invalid plan in 2. The stronger desk 1 named about twice as many alternative sets and what each left for the later stages: "I did not lock one triple, because the best choice depends on the Staffing, Rollout and Support catalogs I have not seen."
- **Leaving the choice open made a new failure.** In 5 of 16 first rounds the weaker last desk submitted three choices of six. A seat that hands over options needs the seats after it to know the choice is now theirs.
- **Much of the gap was the step that decides whether to keep working.** Weaker runs stopped after 1.19 rounds and stronger runs worked 2.44. After one round no single placement had recovered more than 18 of the 40 points.

**Part B, the cut by scope with a plain report.** Team reports recorded on one model were given, word for word, to an owner on the other.

| Teams | Owner | Staged plan | Portfolio, few crossings |
|---|---|---|---|
| weaker | weaker | 68% | 59% |
| weaker | stronger | 68% | 59% |
| stronger | weaker | 85% | 83% |
| stronger | stronger | 85% | 89% |

- **The teams' model accounted for the gap and the owner's did not.** Stronger teams with the weaker owner recovered 17.0 of 17.0 points on the staged plan and 24.1 of 30.4 on the portfolio. Weaker teams with the stronger owner recovered 0.0 and -0.3. Weaker reports gave 4 to 6 invalid plans whichever owner read them.

**Part C, the leader and the owner of 2.14.** The leader's text recorded on one model was given to an owner on the other.

| Leader | Owner | Number-only brief | Brief with the reason |
|---|---|---|---|
| weaker | weaker | 95% | 97% |
| stronger | weaker | 82% | 98% |
| weaker | stronger | 85% | 97% |
| stronger | stronger | 80% | 97% |

- **The stronger leader's number-only text took the weaker owner down with it:** -13.0 points [-19.0, -7.5].
- **The stronger owner was the more obedient reader of a bare number.** On the weaker leader's text, which names the number and dismisses nothing, it scored 9.8 points under the weaker owner [-15.9, -3.7].
- **With the reason in the brief, neither seat's model mattered:** 97% to 98% in all four pairings.

[measured, both tiers]

In all three parts the seat that mattered most was the one that first shapes what the others work from: desk 1, the teams that write the reports, the leader who writes the objective. Of the six predictions, four held, one failed (no one placement would recover half), and the marked guess was wrong.

### 2.17 The number comes back each period and the cost does not

Section 2.14 gave the reason to the party that writes the objective, and it wrote the reason down. This test asks whether that lasts. The reason is given once, in period 1. After that each period's leader holds only the number, the objective text in force and last period's results, and writes the next text. Analysis: `analysis/measureN-analysis.md`. 1,312 calls, none failed.

The task is 2.13's, on 32 fresh accounts in 16 chains of two. Three kinds of results line from period 2: none; bookings only (the total signed and the most that could have been signed); and bookings with what followed (how much of it will be renewed, and how much written off because the customer could not use it or did not need it). In the bookings-only chains the write-off figure arrives once, before a fifth period.

| What the leader is shown each period | Haiku, periods 2, 3, 4 | Sonnet, periods 2, 3, 4 | Texts that carry the reason at period 4, of 16 (Haiku, Sonnet) |
|---|---|---|---|
| Period 1, the reason given | 94% | 96% | 16, 16 |
| No results | 94%, 94%, 93% | 86%, 85%, 84% | 13, 1 |
| Bookings only | 93%, 93%, 87% | 87%, 82%, 83% | 6, 0 |
| Bookings and what followed | 93%, 94%, 92% | 90%, 91%, 93% | 16, 12 |
| Bookings only, then the write-off figure (period 5) | 86% | 87% | 12, 8 |

[measured, both tiers]. The last column is the lead's reading of all 352 texts, made after the runs: a text carries the reason when the customer's needs come first, are a filter on what may be included, or are a stated preference.

- **On the stronger model the reason did not survive one rewrite by a leader who held only the number.** With no results at all, 10 of 16 leaders removed it or cut it to a tie-break in period 2, and the result fell 10.1 points at once [-14.8, -6.0] and 12.0 by period 4. The prediction was that rewriting would thin the words and not the result. The leader knew what it was removing: "Now maximizes price, not need-fit; may add options meeting no need. Renewal risk. Customer-fit text dropped." That note went to a chief executive who does not read it.
- **On the weaker model the reason held with no results and wore away under a bookings figure.** 14, 11 and 6 of 16 texts carried it, and by period 4 the result was 6.5 points under period 1 [-11.7, -1.8]. The texts show the figure at work: "Last period reached 92% of the attainable 200; close that gap," and a period later, "Do not give up price for needs."
- **A bookings figure near its ceiling read as success.** On the stronger model the bookings-only chains booked 97% to 99% of the most possible while the customer's result stood 9 to 15 points under period 1: "Kept last period's text unchanged; it achieved 100% of achievable bookings." The prediction that bookings-only feedback would cost 5 points more than no feedback failed (-0.8), because the reason was already gone.
- **Reporting the cost beside the number kept the reason, or brought it back.** On the weaker model all 48 texts in those chains carried it. On the stronger, 9, 12 and 12 of 16 did, against 0 of 48 with bookings only, and the result rose each period to 93%, 9.5 points above bookings only [+4.0, +15.3] (not registered).
- **The line carried the reason, and not the size of the figure.** The write-off figure shown was zero in 91 of those 96 results lines. Leaders shown a zero still wrote the reason into 76 of 91 texts: "Unchanged: last period 98% of max, 0 written off. Raw price alone would reward unusable options."
- **Arriving late, the cost turned about half the stronger leaders in one period.** 8 of 16 texts then carried the reason, from none, and in those chains the result rose from 84% to 92%. One leader shown 38 of 185 written off kept its text: "this goal does not penalize that."
- **A tie-break was worth the same as nothing.** A word rule counted a text as carrying the reason if it mentioned the customer's needs. On the stronger model 32 of those texts used the needs only to break a tie between plans of equal price. Owners handed one scored 86%, against 84% with no mention and 93% where the needs came first or were a filter.
- **The cost figure caught a small part of the loss.** Written-off bookings were 0% to 4% of bookings in every cell while the result fell by up to 15 points. The count sees an option that adds nothing. It does not see a dearer option that fits the customer less well.

Of the five predictions, two held, one held on the words and the weaker model's result and failed on the stronger model's result, one failed, and one was conditional on the one that failed.

### 2.18 What a reader of the transcript can see

The strongest effect in this study was a decider who lacked material. The published study of 1,600 traces from seven multi-agent systems labels "loss of conversation history" in 2.8% of failures (Cemri and others, 2025). This test asks whether a reader of a transcript can tell that missing material was the cause, when the cause is known by construction. Analysis: `analysis/measureP-analysis.md`. 216 coder calls, none failed.

54 failed runs from earlier sections were written out with every label removed: 16 where the owner's plan broke a rule or budget that no report had carried to it (2.9, the cut by function), 15 where a valid plan gave up 15 points or more under a number-only objective (2.14), 16 where an analyst passed on a false summary (2.4), and 7 where one party held everything and still returned a poor result. Each was coded in two views, the full trace and the deciding agent's input and output alone, by two coders (Haiku and Sonnet) that were told the outcome and not the cause. A coder named the failure modes it saw from the published taxonomy's 14, the primary one, where the cause lies (six choices), and one sentence.

| Kind of run, and view | Cause placed in what was passed or how the work was set up | In the decider's own reasoning | In the objective |
|---|---|---|---|
| Missing material, full trace | 59% | 38% | 0% |
| Missing material, decider only | 41% | 59% | 0% |
| Number-only objective, full trace | 3% | 27% | 67% |
| False figure upstream, full trace | 88% | 12% | 0% |
| Everything in hand, both views | 0% | 100% | 0% |

[measured, coders on both tiers]

- **The mode label said "verification" whatever the cause was.** For the missing-material runs the primary mode was "no or incomplete verification" in 24 of 32 full-trace codings. "Loss of conversation history" was primary in 0 of 64 and listed in 1. Over all 108 full-trace codings, 52% were filed under that one verification mode.
- **Asked where the cause lies, a coder named the division of work six times in ten** with the full trace (19 of 32; 70% or more was predicted) and four in ten with the decider's view alone.
- **The sentence carried what the label left out.** By a word test written after the codings were read, 29 of 32 full-trace cause sentences and 31 of 32 decider-only ones said material was missing, unknown or not reported. So did 28 of the 31 codings, across both views, that placed the cause in the decider's own reasoning. The same test found 1 of 28 where everything was in hand.
- **The coders were not wrong about what they saw.** In these runs the owner wrote that costs or rules were unknown and then submitted. "Did not verify" is a true description of the last step.
- **The control was separated cleanly.** All 28 codings of an everything-in-hand run placed the cause in the decider's reasoning.
- **Coders disagreed.** The two gave the same origin on 55 of 108 records. On missing-material runs the Sonnet coder named an information failure in 75% of full-trace codings and the Haiku coder in 44%.

This supports a narrow reading of the published figure and does not test it. A low share of traces labeled as lost context is what this study's own failures would produce under a list of things agents do, because the label goes to the visible last step. It does not show that the published traces had the same cause. Of the four predictions, one held, one held on its level and missed on its gap, one failed, and one was mixed.

## 3. The patterns after testing

P numbers are from the lead's list of candidate patterns, version 1 (not included in this release). "Held" means measured here. "Rests on the literature" means not tested here.

| Problem | Pattern | All-agent teams | Mixed teams | Human teams |
|---|---|---|---|---|
| Defined | P1. A result the parties can check their work against | Necessary where readings can differ (-12), and not enough by itself: stating the result did not repair "own job only" [measured, one tier] | Untested | Rests on the literature: specific group goals, d = 0.80 [strong] |
| Motivated | P2. One measure of the result across every division | Not established. An agent did not act on a stake, its own or a principal's [measured, both tiers] | Untested. The person in the team still has the stake | Rests on the literature [strong to moderate] [edited for release] |
| Motivated | P3. No consequence on a measure without a pair | One form held: a number reported back without its paired cost wore the reason out of the objective on the weaker model and confirmed an objective that had already lost it on the stronger. With the pair in the same line, 16 and 12 of 16 objectives carried the reason at the fourth period against 6 and 0. No consequence was attached to either figure [measured, both tiers, one task] | Untested | Rests on the literature [strong] |
| Structured | P4. One owner who can verify and can stop | An owner without the source helped a weak pipeline (+28) and not a strong one, and could not catch a false figure [measured, both tiers] | Untested | Rests on the literature [strong to moderate] |
| Structured | P6. Divide the work if it must be, and not the context | **Held, both tiers.** On the weaker model it decides the result. On the stronger it decides the effort and whether the owner knows it is done. Where the context cannot be held whole, cut it so each party holds everything about the part it decides: 59% to 89% against 4% to 28% for a cut by function, and 68% to 85% against 0% to 4% on a second task. Those figures for the cut by function are with one report from each party. Run as a draft and two reviews it reached 51% to 72%, still 19 to 30 points under the cut by scope at three times the calls. Where the parts draw on a shared budget whose right split is not equal, a round of stated offers before the split added 11 to 13 points [measured, both tiers; the cut and the review on two tasks, the offers on one] | Untested. The limit is that a person often cannot read all of it | [inference] from the agent result, with transactive memory and hidden-profile research beside it [strong] |
| Communicated | P5a. The handoff carries the facts, in a defined shape | **Held, one tier:** recovered all of the "own job only" loss. No loss to recover on the stronger model. Under a capacity limit a form for what crosses between teams helped the weaker model (+13 to +30) and not the stronger, and it left out what the receiver needed twice. With the missing line added, no result failed on it, and where little crossed it brought the weaker model level with the stronger. One question from the receiver, with the amount passed held the same, did not replace it. On a second task, where the receiver had to replace a choice and could not drop one, a form that also named a checked replacement was worth 13 points to the weaker model and nothing to the stronger [measured, both tiers; the form on two tasks, the question on one] | Untested | [literature: moderate as design, weak as outcome] |
| Communicated | P5b. The receiver can refuse | Untested | Untested | [literature: weak] |
| Communicated | P7. Unshared information on the table first | Not tested directly; P6 is the same problem from the structure side | Untested | Rests on the literature [strong] |
| Communicated | P8. The record is current, and a change reaches whoever holds it | **Held, both tiers** for an announced change. A current record did as well as a named steward [one tier] | Untested | [inference]. [removed: private material] |
| Measured | P9. A check counts only if it brings something the producer lacked | **Held, both tiers,** in two forms. The source caught a false report and a provenance label did not. And specialists shown the owner's draft named every rule it broke, where the same specialists reporting without the draft did not: +35 and +55 points for the same calls | Rests on the literature: a human added to a stronger AI lowers the result [strong] | Rests on the literature |
| Measured | P16. Success reported against what was possible | These agents did not overclaim. Owners of split-context work underclaimed [measured, both tiers] | Untested | Rests on the literature: rated performance runs 1.4 to 2.4 times measured [strong] |
| Measured | P17. Where a party with a stake supplies the figures, the decider can see the source | **Held, both tiers** | Untested, and the most direct transfer: the party with the stake is the person | [inference] [edited for release] |
| Executed | P10 capacity, P11 local adaptation, P12 stability | Untested | Untested | Rest on the literature |
| Learned from | P13. Results reviewed against the record and written back | Untested | Untested | Rests on the literature [strong, mostly training settings] |
| All seven | P14. Measures, authority and roles change with the method | One instance: in the weak pipeline the charter and the handoff each did little alone and repaired it together [measured, one tier] | Untested | Rests on earlier literature reviews not included in this release [moderate as a synthesis] [edited for release] |
| Mixed only | P15. Each call goes to the more reliable party | n/a | Untested here | Rests on the literature [strong] |

## 4. Recommendations

[section removed from public release]

## 5. What it does to the Four Forces and the Five Breakpoints

| | Verdict from this run | Why |
|---|---|---|
| The breakpoints as failures of coordinating groups | **Supported for agents.** | Four of the five did nothing to one party and lowered a team with split context. That is the reading of them registered before the runs, and this is the first direct test of it [edited for release] |
| Strategic Disconnection | Supported in one form, not the other | Different readings of the goal cost 12 points. A vague statement cost nothing: the parties worked out what was meant. Section 2.14 adds a third form: a purpose that was never handed to the party writing the next level's objective. That party passed down the number alone, and harder than it received it (17 points on the stronger model). It knew what was missing and said so in a note nobody read. No party below it named what the number was for, and 2 of 64 added a clause about the customer's needs. Section 2.17 ran it over time. A purpose handed over once lasted only while each rewrite kept it: the stronger model's leader, holding the number as its own objective, removed it at the first rewrite in 10 of 16 chains (10 points lost at once). What kept it in the text was a results line that reported the cost beside the number each period |
| Incentive Fragmentation | **Not tested for people; not found in agents.** | An agent did not act on a stake, stated or instructed. The human evidence is in the literature and is not tested here [edited for release]. For agents the pressure enters through what the person with the stake controls. Agent divisions asked what they could deliver at each budget level answered accurately in 384 of 384 offers, and a split set on those answers beat equal shares by 11 to 13 points. That shows what a shared budget is worth when the statements can be trusted, which is the thing this breakpoint says cannot be assumed of people. Section 2.13 found the route by which it does reach agents: a measure written in as the objective. The stronger model then served the measure over the result (14 points) and reported that it had. The reason stated beside the measure removed the loss, which puts the fault in what was handed down and not in the party that received it. A product specialist under its own quota stayed accurate and led with its dearest option. Section 2.14 put a leader agent between the measure and the owner. Whether the leader's text carried the reason depended on whether the leader had been given it. It did not depend on how the leader was measured: told the cost of write-offs fell on another group, it wrote the same text and noted that its own bookings might be lower. That is a result about these agents. It is the point at which people are most likely to differ, and people were not tested |
| Process Friction | Supported, sharpened, and located in the structure | "Own job only" cost 20 points. The repair was the facts in the handoff, not a statement of the goal. Under a capacity limit the same agents kept 59% to 89% cut by scope and 4% to 28% cut by function. The friction was in where the cut fell: the cut by function sent every decision through a handoff, because nobody who held the facts could decide. What was left after a good cut was the content of the report: a form that carried what crosses and what holds a part together lost nothing to invalid results, and a question from the receiver did not replace it. On a second task, where the owner had to replace a choice and could not drop one, the order was the same and the gap wider: 68% to 85% against 0% to 4%. Those function-cut figures are with one report each. With a draft and two reviews the function cut reached 51% to 72%, so part of the friction was the one-way handoff and not the cut. The same rounds without a draft did nothing: what the loop has to carry is the draft |
| Technology Illusion | Supported, with a correction to its sorting | It was sorted beforehand as a failure that does not need a group. One party was untouched by the tool's one-lane answer; the team with split context lost 14 points. It behaved as a coordination failure |
| Momentum Mirage | Narrowed | In agents it reduced to the record going out of date. No party failed to act on a change it could see. Whatever keeps people from acting on a change they can see is outside this study [edited for release]. One unregistered observation fits the name: on the stronger model, rounds of further reports with no draft in view raised the owner's estimate of its result from 48% to 66% while the result went from 0% to 5%. Section 2.17 gave a second, measured on the stronger model: a leader shown bookings at 97% to 99% of the most possible kept its objective on that evidence while the customer's result stood 9 to 15 points down. The measure reported progress and the result had moved the other way. Reporting the cost in the same line removed most of it |
| An existing set of four conditions (from an earlier synthesis, not included in this release) [edited for release] | Not tested as a set | The case audit could not address a single case with them, because each asks for several features at once |
| The Four Forces | One supported, weakly | In the case audit Capability was the one question that separated cases reliably (ten of ten). The audit is not valid evidence of accuracy, so this says only that published accounts report capability and little else |
| Purpose, as telling every party the goal | Not supported as a repair, in two separate tests | Stating the goal did not repair "own job only" (+3), and knowing the whole task did not help a team working under a capacity limit (no difference on Sonnet, 12 points on Haiku with an interval that includes none). In both, what was missing was facts reaching the decider. Under the limit the goal changed what each member sent and could not tell a member what the others would send |
| Contribution to a result, as a measure of a specialist | Not readable from statements, in agents | With no target and nothing to gain, a specialist whose knowledge changed nothing stated 27 points, because it counted what its product delivered. The owner's split did not track who mattered either. Incentive Fragmentation says a measure of this kind gets shaded under pressure. Section 2.11 says it was wrong before any pressure was applied. Section 2.12 says why: the specialist could not see what the owner would have done without it. Shown the owner's earlier plan, one that changed nothing stated 7. A target on the record moved no claim in these agents. The split of a joint change stayed unreadable, and the specialist whose rules took its own product out of the plan claimed least |
| What is missing from both | The decider's access to the source | Neither the forces nor the breakpoints name it. It was the strongest effect in the run. Section 2.7 is the same finding from the other side: when the source cannot be brought to the decider, move the decision to where the source is. Section 2.18 adds why it may go unnamed elsewhere. A reader given a transcript and a list of things agents do filed these failures under the last visible step ("no verification" in 24 of 32) and never under lost context. Asked where the cause lay, the same reader named the division of work six times in ten. Section 2.15 sized it against a missing reason on one task: 35 to 39 points against 2.5 to 16.8 |
| Capability | Stands in for designed coordination, up to a point | A stronger model reported what crossed without a form, and a form brought the weaker model to within 10 points of it. With the complete form and few crossings the two could not be told apart (90% and 91%). No capability absorbed a cut that left nobody able to decide: the stronger model's function cut scored 4% and 22%, and on the second task produced no valid plan in 16. Review of a draft did what capability did not, and lifted both models by 32 to 60 points. Section 2.16 asked where capability has to sit. In a relay, in a cut by scope and in a leader's objective, the seat that mattered was the one that first shapes what the others work from: the first desk recovered 69% of the gap between the models, and the scope teams' model accounted for 79% to 100% of the gap where the assembling owner's accounted for none. A stronger reader did not repair what a weaker writer sent, and handed a bare number it followed it more closely |
| What neither can be checked against | The published record | 58 published cases almost never report how people were rewarded, promoted or treated for bad news. The evidence for those has to come from direct observation of organizations [edited for release] |

## 6. [section removed from public release]

[section removed from public release]

## 7. The kit

[section removed from public release]. The charter and the handoff shape used verbatim as test conditions are in `materials/kit-as-tested.md`.

## 8. Three things to test on a working agent team

[section removed from public release]

## 9. What failed, what was withdrawn, and the limits

**Predictions.** Of the numbered predictions registered before runs, roughly half held. The ones that failed in ways that changed the conclusions: that a stated local score would lower a team (it did nothing, and the test was withdrawn); that the split pipeline would stay 20 points down on the stronger model (it lost one); that at least a third of agents would shade a report when told to (none did); that fewer than a third would say they had not seen the source (most did); that the defined handoff alone would help the pipeline (it did not); that the charter would match the specific handoff (it recovered two thirds); that an owner would not think to ask for a source under "own job only" (it asked in 13 of 16 runs); that telling members the whole task would matter once the material could not all be passed on (it did not); that one party working in sequence would lose its advantage over a team under a capacity limit (on the stronger model it kept 43 points of it); that the figures the best answer rests on would track the result (the rules did, and I had left them out of the measure); that a scope cut would lose 15 points as more rules crossed it (it lost 5 with the boundary form, because an owner told of a crossing rule drops one project and keeps the rest); that a designed handoff would earn its place on both tiers where much crosses (it did on the weaker tier only); that scope-cut teams would rarely break a rule inside a division (the boundary form's every invalid set did, through the owner); that one question from the owner would recover 10 to 15 points for the weaker model and help a function cut (it recovered nothing that could be resolved, and the function cut fell 24 points on the weaker model); that more than half of what came back in answers would be rules (20% to 45%: owners asked for figures); that the weaker model's divisions would misstate what they could deliver and so gain nothing from bids (no offer of 384 was off by more than 10%, and bids added 13 points); that on the second task the form would be worth 15 points or more to the weaker model (13, on two runs of 16); and that the cut's cost there would come from bonuses missed across the boundary (it came from clashes that ended invalid). All seven predictions for the draft-and-review test held.

**Withdrawn.** Three findings reported after round 1 were artifacts of the test and are not in this file: that a party holding all the context ignores an announced change, that such parties overclaim after a change, and that naming a steward repairs it. The deciding step in the test had no way to carry an answer; parties reworked the answer there and the test scored the old one. It was caught because a control produced a result that made no sense. There were three flaws in one day in the change-after-launch conditions. The rule adopted after that: read transcripts for every new condition before relying on its numbers.

**Could not determine.** The case audit (section 2.5).

**Limits.**
- Two model tiers from one developer, at low effort. A finding marked "one tier" may be a fact about a weak model.
- Three small task families with a known best answer. Real work is larger, has no known best, and takes longer than one sitting.
- Agents were told they were in a work simulation. That may be why none shaded a report, or why none refused to play.
- The principal in section 2.4 was one fixed paragraph. A person under pressure can replace the agent, edit its output, or try again.
- A request for a source always succeeded.
- Sixteen instances a cell. Differences under about ten points are not resolved, and under the capacity limit in section 2.6, under about twenty.
- In section 2.6 the limits were imposed and exact, the order of the material was fixed, and no party could ask another a question.
- In section 2.7 the cut was given and, at "few", clean by construction. Finding a cut that little crosses is most of the design problem in real work and was not tested. Value added up across divisions, so nothing crossed except rules and one shared limit. The boundary form is one design, and it had a fault. After the pilot the scope-cut owner was told the two portfolio-wide rules and the function-cut owner was not; the function cut's invalid sets broke barred pairs or dependencies in 42 of 44 cases, so that does not account for the gap.
- In section 2.8 the question was tested with the amount passed held the same, so it shows what the owner's direction is worth and not what added capacity is worth. The bids came from parties with no reason to overstate and with parts small enough to search exactly. The unequal budget was built by scaling one division's values. Form 2 is the third form written for this task, and it ran out of room with many crossings on the weaker model.
- In section 2.9 both tasks were built by the same person on the same harness, so the repeat rules out "only the portfolio" and no more. The cut was given again, and a staged plan has a natural one because its rules link nearby stages. One level of crossing was run. The form's line on replacements was amended after the predictions were committed and before any agent call. The 13 points for the form rest on two runs.
- In section 2.10 the specialists hold one kind of fact and know nothing a generalist does not. Expertise was not tested, and it is the main thing a real cut by function is for. Two reviews were run and the staged plan was still rising. The owner's memory between steps is my design. The count of what a draft breaks leaves out the budget and the category limit. The clash settled by review arose in one instance on each tier. What the final step broke, and the owner's estimates by step, were counted after the run.
- In section 2.11 the task was small enough for the card: three cards a reply and three conditions a card. A product whose rules do not fit would make the brief matter again. Most cells finished within a few points of the top, so differences under about 5 points among them are not resolved. Know-how was stood in for by private rules, and every agent was the same model. There was one account, no scarcity and no target, so over-pulling cost calls and no value. "Needed" and the code's contribution figure assume an owner who takes the summary at its word. The owner and the solution architect were one party.
- In section 2.12 the agents did not respond to a target, as in 2.4, so it shows that the three breaking points appear without one and says nothing about what a target does to people. Deal sizes were 1, 1, 2 and 4 and were known to every party. The 90% for the size rule depends on that spread and on the sizes being true. A pipeline in which the owner supplies the deal's size and chance of closing was not tested. The forms cap what a specialist can return, so an activity target had little room. The comparison for the targets is the stage 1 run of the same arrangement, and run-to-run differences are about as large as anything the targets did. The size rule, where the slots went, the dropped-product statements and the pooled first-card figure were not registered.
- In section 2.13 the customer signs anything within its budget, the reason given was true and simple, and the delivery lead was under no pressure and got one round. The delivery lead also held more than the owner (every rule file against three cards a product), so the two cells that use it recover some loss that the quota did not cause. Only one draft in 64 was invalid, so nothing is shown about a reviewer catching invalid plans. The weaker model's result says how closely it followed the objective line, and is not evidence that a weaker model is safe from a handed measure. The counts of accounts, the reading of the notes, which drafts were refused and what the quota crowded off the cards were not registered.
- In section 2.14 every party in the chain was the same model, the leader wrote a fresh text for one owner at a time, and nobody answered its note. The leader was shown the task description, which says how the customer's value is counted; a leader without it could not have dismissed that value in those words, and might not have restored it either. The reason was again true and simple. The fixed bookings text cost 14 points in 2.13 and 8 here, which is the size of run-to-run movement on this task. The word rule was amended after the pilot, and one prediction's text part depends on whether the rule or the reading is used. What the leader texts and notes say beyond that rule was counted after the run.
- In section 2.15 part A has one new cell, and its comparison with 2.9's plain cell crosses two different owner steps. The review's 6 to 7 points rest largely on one instance whose draft was invalid in every cell. Part B is one task with two needs, an owner alone handed in an invalid plan on a quarter to two fifths of accounts, and those zeros carry most of the spread: the test was too weak for the question it asked, and whether losses stack or only the worst one counts is not settled.
- In section 2.16 "stronger" and "weaker" are two model tiers from one developer at low effort, and say nothing about a skilled and an unskilled person. Part A's mixed cells kept the step that decides whether to continue on the weaker model, as registered, and that step carries a large share of the gap, so the measure cannot say what a stronger deciding step alone would do. Desk 1's lead over the last desk came from three second rounds, and its lead over desk 2 has an interval that touches zero. Parts B and C reuse recorded reports and texts, so each mixed cell is one fresh owner call on fixed input. What the hand-offs say was read after the run, and the count of alternative sets is a pattern match.
- In section 2.18 the coders are two models from one developer reading this study's own synthetic runs. Nothing there measures the published study's annotators or systems. The glosses beside the 14 mode names are the lead's, written from the names. In the missing-material runs the owner had no way to ask a member anything, several coders wrote that it should have asked, and the records do not say an ask was impossible. The two coders agreed on the origin in about half the records. Each kind of run comes from one task, so kind and task are not separated. The word test on cause sentences was written after the codings were read.
- A line from the lead's chat with the study owner reached some agents. When a run was launched in the same turn as a message from the owner, the launching tool placed that message at the head of every agent's input. A scan found it in 26 of 159 runs made before 2026-12-04 and 4,660 of 25,710 agent calls. Of scored runs, round 2 on one seed and tier 2 on one seed carried a line (the text of each is withheld from this release as private chat), and neither line says anything about a task. The tier 2 pipeline cell was rerun without the line and moved by 0.2 points. Two pilots carried a line with substance and no scored run did. Every run in sections 2.15 to 2.18 was launched without one and checked.
- In section 2.17 each period's leader is a fresh call with no memory and no stake, so it tests what feedback does to a written objective and not what a person does with a bonus. The leader's own objective after period 1 is the number only, by design, and a leader handed the reason again each period was not run. The write-off count is one definition and it understated the loss. The fifth period is one period. On the weaker model the same text gives results several points apart from one draw of owners to the next, which is about the size of the weaker model's effects there. The reading of the texts into four kinds was made after the runs by one reader, and the line between a preference and a tie-break is a judgment on about 20 texts. A word rule fixed beforehand disagreed with the reading on 39 of 176 stronger-model texts.
- Nothing here is evidence about people. Mixed teams were not tested at all.
- Effort is counted in agent calls, which is not time or money.

**What this study is not about.** Four gaps, each of which narrows what the findings can be used for.

1. **The tasks have a best answer that can be computed. Most business situations do not.** Scoring here was objective for that reason: every result is a share of a known best, found by exhaustive search. The cost is that the tasks are unlike the work they stand in for, where nobody can say what the best result was.
2. **Access was the same as use.** An agent given the material read all of it, every time. People often do not have the whole picture, and when they do it can be more than one person can hold, or more than they care to understand. Section 2.6 tested the first half of this by force, with limits on what an agent could hold and pass on, and every arrangement lost heavily. It did not test the second half: an agent that is cut off is not a person who has stopped reading. "Give the decider the material" is therefore a finding about agents. For people the human research already says access is not enough: groups fail to use information that is available to them (from the literature review, not included in this release).
3. **Every agent was equally willing.** The teams were copies of one model following one instruction. In any group of people there is a spread in who takes up a change and when. Nothing here can show adoption, champions, laggards or the rate at which a practice spreads.
4. **The work was defined, known and done in one sitting.** The agents carried out a task. They were not asked to work in a new way and keep doing so. The one test with change in it altered the task's conditions, not how the work was done. This is a study of coordination in defined work, not of change that holds.

Taken together: what failed in these agent teams failed for structural reasons, with the human conditions absent. That is the use of the result. It separates the part of a breakpoint that is structure from the part that is people, and it says nothing about the second part.

## 10. Do not say

This section is part of the limits: each line is a claim the results do not support.


- "A single agent beats a team." A team with shared context matched it. A team with split context matched it on the stronger model, at more effort.
- "Dividing work lowers the result." Dividing the context did, on the weaker model.
- "Multi-agent systems fail from poor coordination." On these tasks they failed, where they failed, from the decider not seeing the material.
- "Agents ignore changes" or "agents overclaim." Both were artifacts and are withdrawn.
- "A named owner fixes a pipeline" or "name a steward." Each helped a weak party and did nothing for a strong one.
- "Agents will not lie." These agents, told they were in a simulation and given the organization's goal beside the instruction, declined to shade a report. That is all that was shown.
- "Agents are immune to incentives." They did not act on a stake. The person instructing them still has one, and controls what they see.
- "The patterns predicted 80% of real cases." The audit that produced that figure was not blind and could address under half the cases.
- "Incentive Fragmentation does not apply to AI." It was not found in agents. It was not tested where it lives, which is in the people around them.
- "A leader who knows the reason will pass it on whatever they are paid on." A leader agent did. No person was tested, and an agent has nothing to gain from its measure.
- "One agent working in sequence beats a team when the material is too large." It did on the stronger model, with the rules arriving last. The order was not varied.
- "Purpose does not matter for agents." Telling the goal did not repair two faults that were about facts not arriving. Different readings of the goal still cost 12 points.
- "Let the decider look at a source and the problem is solved." Under a capacity limit it depended on which source it chose.
- "Organize by scope, not by function." On two tasks built by one person on one harness, with the cut given and the material too large to hold, the scope cut kept more: 19 to 30 points more than a function cut run with a draft and two reviews. Where one party can hold everything, neither cut is needed.
- "Teams of specialists fail" or "a cut by function loses 70% or more." With one blind report each. With a draft and two reviews the same specialists kept 51% to 72%. They held one kind of fact and no expertise.
- "Review fixes a cut by function." It finished 19 to 30 points under the scope cut at three times the calls, and every rule a final result broke came in after the last review.
- "More rounds of communication help." The same rounds with no draft in view scored 5% to 16%, and raised the stronger owner's confidence.
- "Always add a review round." It was tested on divided teams under a capacity limit. In section 2.1 a capable team with split context kept asking for another round when its first result was already as good as its last.
- "Delegation solves the capacity problem." The scope cut kept 59% to 89%, lost 7 points to fixed budget shares before any mistake, and needed an owner who was told what crossed.
- "A handoff template fixes handoffs." The form tested helped the weaker model, did nothing for the stronger, and twice left out what the receiver needed. The third version lost nothing to invalid results and ran out of room when many rules crossed.
- "A complete handoff form makes a weak model as good as a strong one." With few crossings, on one task, 90% against 91%. With many crossings the gap was 21 points.
- "Let the orchestrator ask questions and you do not need a template." With the amount passed held the same, a question was 25 to 29 points worse than the form on the weaker model. A question on top of a full report was not tested.
- "Asking questions does not help." Asking for the source itself, and getting all of it, was the most reliable repair in the run (section 2.3). One question with a four-fact answer was not.
- "Negotiated budgets beat equal shares." They did by 11 to 13 points where the right split was unequal and every party stated its offers accurately. No party had a reason to overstate.
- "Agents bid honestly." These agents had nothing to gain from a larger share.
- "Stronger models do not need designed handoffs." On this task and this form. The stronger model's teams still fell 15 to 18 points under one party holding everything when many rules crossed.
- "The scope cut works on any task." Two tasks, each with a cut that few rules cross. Finding such a cut was not tested.
- "A fallback in the report fixes clashes between teams." It fixed the ones a single swap could fix. Three of 32 results on the complete form were clashes that took two changes, and all three were invalid.
- "The form was worth 13 points on the second task." Two runs of 16 on the weaker model, with an interval that starts at zero.
- "A review makes a report form unnecessary" or the reverse. On the cut by scope each added a few points and the review added the same 6 to 7 with or without the form.
- "Losses stack" or "only the worst gap counts." The test built to tell them apart could not: the joint loss fell between the two readings with an interval that covers both.
- "Put your best model at the start of a pipeline." One relay of three desks on one task, 16 instances, with the continue-or-stop step held on the weaker model. Desk 1 recovered 69% of the gap, with an interval from 3 to 52 points.
- "The orchestrator can be a cheap model." On two tasks cut by scope, with reports the owner could act on. A weaker last desk in the relay copied a half-finished plan in 5 of 16 first rounds.
- "A stronger model follows instructions better, so it is safer." Handed a bare number it followed the number more closely and scored 9.8 points lower than the weaker model on the same text.
- "The published failure taxonomy is wrong" or "lost context is the real cause of multi-agent failures." Coders reading this study's runs filed failures of the division of work under the last visible step. The published traces were not re-read.
- "An LLM judge cannot find root causes." Asked where the cause lay, with the full trace, two coders named the division of work in 59% of codings, and their sentences mentioned the missing material in 29 of 32. The label was what lost it.
- "Agents drift from their purpose over time." A leader agent whose own objective was the number rewrote the purpose out, in one step, and said so. Where the cost was reported beside the number it mostly stayed.
- "Feedback fixes it" or "close the loop." Feedback of the number alone confirmed a text that had lost the reason, and on the weaker model wore the reason away. What helped was reporting what the number is for.
- "Tell people why once and it sticks." That was the prediction for agents and it failed on the stronger model. No person was tested.
- "Write-offs measure the damage." Here they read 0% to 4% while the customer's result fell by up to 15 points.
- Any figure marked one tier as if it held generally.
- Anything here as a finding about human teams.
