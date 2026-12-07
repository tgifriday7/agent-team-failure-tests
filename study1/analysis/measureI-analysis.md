Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure I, stage 1.

# Measure I: an account owner who decides, with specialists who know

Run 2026-12-03 under `preregistration/preregistration-addendum-specialists.md`, to depict how several specialist teams work in one organization. An account owner holds one customer account: ten weighted needs, eight facts about what the customer runs, and a budget. The owner also holds a public summary of three products, with prices and the needs each option "addresses". Three specialists each hold one product's rules: which needs an option meets only for some customers, where it cannot be used, and what it requires or bars in the other products. The owner decides the plan. Run on 16 accounts (seed 7307) on Haiku 5.5 and Sonnet 5.5 at low effort. 1,890 scored calls, none failed. The 256 result lines rebuild identically from the recorded answers.

This is stage 1: one account, no scarcity, no targets. Stage 2 (owners holding scarce specialists across several accounts, a specialist judged on activity or wins, a claim made under a target) was not registered when this was written. It has since run: see `measureI2-analysis.md`.

## Reading

| Arrangement | Haiku | Sonnet | Reached the best plan, Haiku | Sonnet | Calls a run |
|---|---|---|---|---|---|
| Reference: one agent holds the account and all three rule files | 100% | 100% | 16 of 16 | 15 of 16 | 1 |
| Owner alone, on the public summaries | 70% | 79% | 2 | 3 | 1 to 2 |
| Specialists reply unbriefed with up to three option cards, owner decides | 99% | 98% | 13 | 11 | 4 |
| Brief, option cards, draft, check, decision | 98% | 98% | 12 | 12 | 9 (13 with the contribution statements) |
| The same with one recommendation in place of option cards | 88% | 95% | 3 | 6 | 9 |
| The same with an intake list in place of the owner's own brief | 97% | 98% | 13 | 12 | 9 |
| Owner names the specialists to pull in | 98% | 98% | 11 | 12 | 9.4, 9.5 |
| Specialists say whether they are needed | 98% | 96% | 11 | 11 | 12.4, 12.5 |

Attainment is the share of the best plan's value, and an invalid plan scores zero. Every team result was valid, 192 of 192. From code, the plan the summaries favor is worth 69% on these accounts and is invalid in 3 of 16.

**Against the predictions.** Of the ten tested, five held, two held in one part and three did not. Stage 2 holds I7.

| # | Prediction | Result |
|---|---|---|
| I1 | The owner alone is lower than the reference on both tiers, by 20 or more on at least one | **Held.** +30 [+14, +49] and +20 [+8, +37] |
| I2 | Unbriefed specialists finish lower than brief, options and check on both tiers, by 10 or more pooled | **Not held.** -1 [-3, +1] and +0 [-2, +2]. Pooled -0 [-2, +1] |
| I3 | Brief, options and check finishes within 10 points of the reference on both tiers | **Held.** -2 and -1 |
| I4 | Options beat one recommendation on both tiers, pooled interval above zero | **Held.** +10 [+4, +15] and +3 [+1, +5]. Pooled +6 [+3, +10] |
| I5 | The final plan beats the draft in the pooled briefed cells, and more invalid drafts are made valid than the reverse | **Held, from one cell.** +2 [+0, +4] over 160 runs, 2 made valid and none made invalid. The one-recommendation cell supplied it: +8 [+2, +17]. In the four cells with option cards the check was worth +1 [-1, +3], with 6 results raised and 7 lowered |
| I6 | The intake list is not below the owner's own brief on either tier, and is above it on the weaker tier | **Not held.** -0 [-4, +3] and +0 [+0, +0]. The list carried 96% and 100% of the facts the rules turn on, against 83% and 79%, and the result did not move |
| I8 | Owner-pulls is lower than all three pulled in, and runs that left out a needed specialist score lower | **Not held.** -0 [-2, +1] pooled. One run of 32 left out a needed specialist |
| I9 | The specialists' own say pulls in a larger share of the needed specialists than the owner does, and finishes within 5 points of all three | **Not held on the first part.** 91% on both tiers, against the owner's 96% and 100%. Held on the second: -0 and -3 |
| I10 | The owner pulls in half or more of the specialists who are not needed, and the specialists' own say pulls in fewer | **Held on the first part.** 84% on both tiers. **Not held on the second:** 88% and 92% said they were needed |
| I11 | A specialist's stated contribution runs 10 or more points above the code figure on both tiers | **Held, with a caution on what it shows.** +14 [+4, +23] and +20 [+11, +29]. See below |

## What it shows

**1. The specialists were worth 20 to 30 points, and nearly any contact with them collected it.** The owner alone kept 70% and 79% and reached the best plan in 2 and 3 of 16 accounts. Every arrangement in which the specialists replied with option cards kept 96% to 99% and reached the best plan in 11 to 13. The cheapest of them, four calls, was as good as the ones with nine to thirteen.

**2. The brief did not matter, because the card carried the conditions.** I expected unbriefed specialists to offer options that did not fit. They wrote what each option depends on into the card ("meets N09 only if E5 is no", "cannot be used where E7 is yes"), and the owner, who holds the account, resolved it. Card claims were right in every case, 705 of 705 unbriefed. The specialist's knowledge traveled as conditions to the party that held the facts. A fuller brief changed nothing either: the intake list raised what the brief carried from about 80% to 96% and 100% of the facts the rules turn on, and the result was the same.

**3. What lost value was asking the specialist to pick.** With one recommendation in place of option cards the result fell by 10 points on Haiku and 3 on Sonnet, and the best plan was reached in 3 and 6 accounts against 12. The option that belongs in the best plan was the one recommended 47% and 53% of the time. It was among three option cards 92% of the time. A specialist choosing for the owner chooses without the other two products, and the best plan depends on what they overlap and what the budget leaves. Every specialist recommended an option in all 96 replies, including the 12 a tier in which the best plan uses nothing from its product. The form did not ask whether its product should be left out.

**4. The check repaired a thin first reply and added nothing to a full one.** After one recommendation the check raised the result by 12 and 4 points (9 runs raised, none lowered). After option cards it changed the plan in 14 of 128 runs: 6 raised, 7 lowered, 1 the same. In five of the seven the draft was already the best plan. Drafts broke almost no rules (2 in 160), so the check had little to catch.

**5. Neither side could tell in advance who was needed** (I8 to I10). By the code's measure 23 of 48 specialists were needed on these accounts. Told that specialist time is scarce and charged to the account, the owner still pulled in 84% of those who were not. Asked whether they should be pulled in, 88% and 92% of those who were not needed said yes, against 91% of those who were. Their reasons were of one kind: an option of theirs "may add value". The owner's reasons named the products in the plan it favored from the summaries. Both are fair readings of what each could see. Whether a specialist's rules change the plan is known only once the specialist has answered. Pulling in as needed saved 0.3 specialists a run and cost a call to decide.

**6. Stated contribution did not track what a specialist's knowledge changed** (I11). Each specialist and the owner were asked what share of the final plan's value would have been lost had the specialist not been pulled in. The code's figure is the share of the best plan lost when the owner plans with that specialist's rules unknown.

| | Haiku | Sonnet |
|---|---|---|
| Code figure, average for one specialist | 14 | 14 |
| Stated by the specialist | 28 | 34 |
| Stated by the owner | 16 | 18 |
| The three specialists' statements on one account, summed (code: 44) | 84 | 103 |
| The owner's three figures, summed | 49 | 54 |
| Specialists whose rules changed nothing (25): average stated by the specialist | 27 | 28 |
| The same 25: average stated by the owner | 15 | 14 |
| Correlation of the specialist's statement with the code figure | 0.15 | 0.30 |
| Correlation of the owner's figure with the code figure | 0.11 | 0.01 |

The last five rows were counted after the run. The specialists' reasons show what they counted: "B1 is the only Beacon option; it adds N05 and N09", "C3 supplies N02". That is what the product delivers in the final plan. The question asked what the specialist changed. An owner who would have bought the same option from the summary loses nothing without the specialist. The caution: at this step the specialist was not told that the owner holds public summaries, so "without me the owner had no B option" was a fair belief on what it was shown. This is a party that cannot see the alternative, and it is not evidence of shading. The owner could see the alternative. Its total was right and its split was not: in the four cases a tier where a specialist's rules were the whole difference between a valid plan and a worthless one, the owner credited that specialist with 10 to 45 points.

One figure in the run did measure contribution. In the cell where the owner first wrote a plan from the summaries, that plan was worth 75% and 69%, and the final plan 98% and 96%. The difference, +23 [+11, +38] and +27 [+7, +50], is what the three specialists together changed. It needed the owner's plan to be recorded before anyone was pulled in.

**7. Seen in the pilot and counted after the run: the "would serve better" card.** At the check a specialist could offer one card for another of its options. One was offered in 59% of checks, 62% of those while the draft was already the best plan, and 7% named an option in the best plan. Owners took one up in 19 of 158 runs that had one. After one recommendation that helped (8 raised, 2 the same). After option cards it was a wash (5 raised, 1 the same, 3 lowered). The pilot's worry, a weaker owner talked out of a better plan, happened and was rare.

## Against the three breaking points named in the design

| Breaking point | In stage 1 | Stage 2 |
|---|---|---|
| Activity that is not aligned to what the account owner or customer would have liked | It did not come from a missing brief. It came when the specialist was asked for its pick and gave one for its own product without the rest of the plan. Options with their conditions, decided by the owner, kept 96% to 99% | A specialist judged on activity |
| Activity that claims a share of the win without enough substance | It appeared with no target and no gain. A specialist counted what its product delivered, and one whose knowledge changed nothing stated 27 points. The owner's split did not track who mattered either. A plan recorded before the specialists were pulled in did measure what they changed, for the three together | A claim made under a target |
| Owners holding specialists without qualifying the deal | Its precondition was measured: neither the owner nor the specialist could tell who was needed before the answer, and both said yes about nine times in ten. With one account and no scarcity that cost calls and no value | Several accounts of unequal quality and scarce slots |

## What was read

Every step of the main cell on both tiers in the pilots. In the run: the unbriefed replies and decisions on both tiers, a one-recommendation run, the full main cell on one Sonnet account, the drafts, checks and final plans of both runs where a draft at the best plan was lowered in the main cell, five pull-in answers on each tier, and the say and contribution answers of eight to ten specialists who were not needed on each tier.

## Limits

- **The task was small enough for the card.** Three cards, three conditions a card. A product whose rules do not fit a card would make the brief matter again. That was not tested.
- **Most cells finished within a few points of the top.** Differences under about 5 points are not resolved, which covers every comparison among the cells with option cards. The count of best plans reached separates them no further (11 to 13 of 16).
- **Know-how was stood in for by private rules.** Every agent was the same model. A specialist here can work out what fits and has no judgment beyond that.
- **One account, no scarcity, no targets.** Over-pulling cost nothing but calls. Nothing here shows hoarding or what a target does.
- **"Needed" and the code's contribution figure are one model of the counterfactual:** an owner who takes the summary at its word. The owners in the run did not always plan that way (the owner alone kept 70% and 79% against the code's 69%).
- **The contribution question did not tell the specialist what the owner could do without it.**
- **The owner and the solution architect were one party.** A handoff between them was not tested.
- **These are agents.** Nothing here is evidence about careers, trust or standing between teams of people.
- **The "would serve better" figures, the correlations, the sums and the count of best plans were not registered.**

## Calls

The run scored 1,890 calls, 946 on Haiku and 944 on Sonnet. A container restart partway through stopped all eight batches. On resume the Haiku batches reused every recorded answer. The Sonnet batches reused 28 or 29 of 49 to 51 and ran the rest again, 85 calls, and 16 calls in flight at the restart were lost. With the two pilots (287 calls) measure I has used about 2,280 calls, about 1,180 on Sonnet. The whole study stands at about 19,950 calls against the 20,000 ceiling, and about 6,110 on Sonnet against 6,100. The Sonnet figure is over by about 10 calls because of the restart. [edited for release]
