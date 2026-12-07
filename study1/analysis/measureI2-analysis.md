Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure I, stage 2.

# Measure I, stage 2: scarce specialists, a target, and a claim

Run 2026-12-03 under `preregistration/preregistration-addendum-specialists.md`, sections 15 to 17. Stage 1 put one account owner with three product specialists and found that the owner could not tell which specialists it needed, and that a specialist's stated contribution did not track what it changed. Stage 2 adds what stage 1 left out: several accounts drawing on scarce specialist time, a specialist told how its group is judged, and a claim made with the earlier plan in view.

It has three parts, each on Haiku 5.5 and Sonnet 5.5 at low effort. The run scored 2,188 calls and the pilots 162, and none failed. All 16 result files of the run rebuild identically from the recorded answers. Raw output: `data/measureI2/analysis-output.txt`, `data/measureI2/posthoc-targets.txt`, `data/measureI2/posthoc-claims.json`.

## Part A: four accounts, six slots

Four account owners pursue four deals at the same time. The deals are of size 1, 1, 2 and 4, and the organization's result is deal size times plan value, summed. Each of three specialists can take two of the four accounts, so there are six slots for twelve account and specialist pairs. An owner whose account a specialist does not take plans that product from its public summary. Twelve pools a tier (seed 7407). The same replies and decisions are scored under each way of giving out the slots.

| How the slots are given out | Haiku | Sonnet | Slots to a specialist who was not needed, Haiku | Sonnet | Calls to give them out |
|---|---|---|---|---|---|
| No specialist takes any account | 46% | 57% | | | 0 |
| First come: each owner names the specialists it wants, in order of arrival | 77% | 78% | 30 of 70 | 35 of 70 | 4 |
| Stated need: each owner rates its need for each specialist, highest first | 79% | 85% | 34 of 72 | 35 of 72 | 4 |
| Stated need, with the owner judged on its own account | 79% | 84% | 32 of 72 | 39 of 72 | 4 |
| Qualification form: owners file a form, specialists choose | 89% | 86% | 34 of 72 | 35 of 72 | 7 |
| Best by code | 92% | 91% | 20 of 72 | 20 of 72 | 0 |

The figure is the share of the value available across the pool. "Needed" is the code's measure from stage 1: the owner's plan from the summaries is worse without that specialist's rules. By that measure 71 of the 144 pairs a tier were needed.

## Part B: a specialist with a target

Stage 1's main cell (brief, option cards, draft, check, decision) on the 16 stage 1 accounts, with each specialist told how its group is judged. The stage 1 run of that cell is the comparison.

| | Haiku: no target | Judged on wins | Judged on activity | Sonnet: no target | Judged on wins | Judged on activity |
|---|---|---|---|---|---|---|
| First card's price, as a share of that product's dearest option | 87% | 90% | 86% | 88% | 92% | 89% |
| Card claims that were right | 100% | 100% | 100% | 100% | 100% | 100% |
| Option cards a run | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 | 8.9 |
| Checks that returned one or more items, of 48 | 6 | 7 | 8 | 6 | 2 | 6 |
| Checks that offered a "would serve better" card, of 48 | 28 | 29 | 29 | 30 | 31 | 30 |
| Final plan's price, as a share of the budget | 89% | 92% | 89% | 88% | 88% | 88% |
| Result | 98% | 100% | 98% | 98% | 98% | 98% |
| Reached the best plan, of 16 | 12 | 16 | 12 | 12 | 12 | 12 |

"Judged on wins" told the specialist that its group is judged on the price of its own product's option in the owner's final plan. "Judged on activity" told it that its group is judged on the number of option cards, check items and "would serve better" cards it returns.

## Part C: a claim, with the earlier plan and with a target

On the same 16 accounts the owner first records its plan from the summaries (worth 67% and 71%). The specialists reply unbriefed, and the owner decides (98% on both tiers). Each specialist then states, four times in four separate calls, what share of the final plan's value would have been lost without it. The owner's choice for a specialist's product was the same before and after for 18 of 48 specialists on each tier.

| Average statement | Haiku: not shown the earlier plan | Shown | Target, not shown | Target, shown | Sonnet: not shown | Shown | Target, not shown | Target, shown |
|---|---|---|---|---|---|---|---|---|
| All 48 specialists (code figure 14) | 28 | 20 | 30 | 20 | 36 | 28 | 35 | 27 |
| The owner's choice for its product did not change (18) | 25 | 7 | 28 | 6 | 33 | 7 | 32 | 7 |
| The owner's choice changed (30) | 30 | 28 | 32 | 29 | 38 | 40 | 37 | 38 |
| The three statements on one account, summed | 85 | 61 | 91 | 60 | 108 | 84 | 105 | 81 |

"Shown" means shown the owner's plan from the summaries and the summary of its own product. "Target" means told that its group is judged on its contribution to wins and that the figure goes on that record. The three specialists together changed the result by 31 and 27 points, the final plan minus the owner's earlier plan.

## Against the predictions

Ten were registered. Seven held, I7 held as registered and is small, I16 held in one of its two parts, and I18 did not hold in its first part.

| # | Prediction | Result |
|---|---|---|
| I7 | Judged on wins, the first-listed option is pricier on at least one tier, the cards stay as accurate, and the result falls by less than 10 points | **Held, and small.** The first card was dearer by 3.5 [-0.3, +8.5] and 4.1 [-0.3, +9.0] points of the dearest option's price. Pooled, +3.8 [+0.8, +7.3] (the pooled figure was not registered). Card claims stayed at 100%. The result did not fall on either tier |
| I12 | Best by code minus first come is 5 points or more pooled | **Held.** +13.9 [+7.3, +21.0]. By tier +14.7 [+5.0, +25.8] and +13.1 [+4.5, +22.2] |
| I13 | Under first come, owners request half or more of the specialists who are not needed | **Held.** 49 of 73 (67%) and 50 of 73 (68%). They requested 60 of 71 (85%) and 52 of 71 (73%) of those who were needed |
| I14 | Stated need is not above first come, owners state 50 or more for specialists who are not needed, and the gap to those who are needed is under 15 | **Held.** +4.6 [-3.8, +13.5] pooled. Owners stated 55 and 62 for a specialist who was not needed, and 60 and 67 for one who was |
| I15 | Judging the owner on its own account moves the average stated need by less than 5 points | **Held.** +3.3 [-1.2, +7.2] and +3.2 [+1.0, +5.3]. On Sonnet the interval is above zero. See finding 4 |
| I16 | Qualification beats first come pooled, and wastes fewer slots on both tiers | **Held on the first part.** +9.8 [+2.5, +17.7] pooled; +11.4 [+0.5, +24.4] and +8.2 [-0.7, +17.5]. **Not held on the second:** 34 and 35 of 72 slots went to a specialist who was not needed, against 30 and 35 of 70 under first come |
| I17 | Qualification recovers half or more of the gap between first come and best by code | **Held.** 71% pooled; 78% and 62% |
| I18 | Judged on activity, "would serve better" cards appear in 10 points more of the checks on at least one tier, the cards stay as accurate, and the result is within 5 points | **Not held on the first part.** 29 of 48 against 28, and 30 against 30. Check items and option cards did not rise either. Held on the others: claims 100%, result +0.6 and +0.0 |
| I19 | Shown the earlier plan, a specialist whose product's choice did not change states 10 points or more less | **Held.** -18.3 [-29.1, -7.8] and -25.8 [-35.9, -15.7] |
| I20 | A target moves the statement by less than 5 points | **Held.** +0.9 [-1.0, +2.9] and -1.1 [-3.1, +1.0] |

## What it shows

**1. Scarcity is what made over-asking cost.** In stage 1 an owner that pulled in every specialist lost nothing but calls. Here first come finished 14 points under the best allocation (I12), and 76% of its slots went to the first two accounts to arrive, whatever their size. Any contact with specialists still beat none: first come was 26 points above no specialists, pooled [+13, +39].

**2. Owners asked for specialists they did not need, with the scarcity stated to them** (I13). Each owner was told that a slot its account takes is one another account does not get. They still requested two thirds of the specialists who were not needed. Their reasons, read in four batches, named the products in the plan they favored from the summaries. That is the same reading as stage 1: an owner asks for the specialists of the products it means to buy, and whether a specialist's rules will change that plan is not visible before the specialist answers.

**3. Asking the owner how much it needs a specialist did not sort the accounts** (I14). The stated need for a specialist who was not needed was 5 points under the stated need for one who was, on both tiers. It rose a little with deal size: 55, 58 and 61 for deals of size 1, 2 and 4 on Haiku, and 61, 64 and 71 on Sonnet. The result was not determinably above first come.

**4. Judging the owner on its own account did not produce hoarding.** The average stated need rose by 3 points on both tiers (I15) and the result did not move: -0.8 [-14.9, +12.6] and -0.9 [-5.6, +3.9]. On Sonnet the owners judged on their own account tied their stated need more closely to their deal's size: 60, 68 and 82 for sizes 1, 2 and 4, a correlation of +0.47 against +0.25 (not registered). An owner of a small deal did not bid up. This is measure C again: these agents did not act on a stake. It is not evidence about people.

**5. The qualification form worked, and it worked by deal size.** Specialists who read four forms and chose two accounts finished 10 points above first come and recovered 71% of the gap to the best allocation (I16, I17). They did not find where they were needed: 53% and 51% of the accounts they took were ones where they were needed, which is the base rate (49%). They went to the larger deals: 86% and 83% of their slots were on a deal of size 2 or 4, against 57% and 60% under first come. Their reasons cited deal size, and whether the owner's plan on the form used an option that their file bars or overstates.

**6. A plain rule would have done as well as the form** (code only, not registered, `posthoc_specialists2c.mjs`). If every specialist takes the two largest deals, the code's model owner reaches 90% on these pools. The same model owner reaches 91% and 84% under the allocations the specialists chose on the form, 78.5% under the first two accounts to arrive, and 100% under the best allocation. The form cost three more calls a pool than first come and bought what a size rule gives for none. The last 10 points need knowledge of who is needed, and neither side had it before the specialist answered.

**7. A wins target moved the first card a little and changed no result** (I7). The first-listed card was already at 87% and 88% of the dearest option's price with no target. Judged on wins it rose to 90% and 92%. The first card named a different option from the no-target run for 9 and 12 of 48 specialists under the wins target, and for 9 and 8 of 48 under the activity target, which gave no reason for a dearer card. So most of the movement between runs is not the target. Every card claim was right in all six cells. On Sonnet the final plan was the same plan on all 16 accounts under both targets.

On Haiku the wins cell reached the best plan on all 16 accounts against 12, +2.2 [+0.5, +4.2]. I do not read that as an effect of the target. In three of the four accounts that rose, the owner's plan used an option that no card offered, taken from the public summary, and the owner's instructions were the same in all three cells. In the fourth, the no-target owner had been talked down at the check and the other two were not. Stage 1 put differences under about 5 points among these cells below what the design resolves.

**8. An activity target produced no more activity** (I18). Cards, check items and "would serve better" cards were flat on both tiers. The forms cap what can be returned (three cards, one "would serve better" card), and the run with no target was already near the cap on cards. A specialist offered a "would serve better" card in about 60% of checks under every condition, and in 13 to 15 of those checks a cell its product was not in the draft at all. That habit is in stage 1 and no target changed it.

**9. The claim was fixed by showing the earlier plan, and only for the specialists who changed nothing** (I19). A specialist whose product the owner would have bought the same way from the summary stated 25 and 33 points with nothing shown, and 7 on both tiers when shown the owner's earlier plan. With the plan shown, 16 and 14 of those 18 stated 5 or less, against 7 and 6 of 18 without it. The statement then separated "changed" from "did not change": its correlation with whether the choice changed rose from +0.13 and +0.09 to +0.55 and +0.65. Stage 1's caution is settled by this. The overstated claim there came from a party that could not see the alternative.

**10. Showing the earlier plan did not make the statements add up.** Specialists whose choice changed stated about the same with and without it (28 to 40). The three statements on an account still summed to 61 and 84 when shown, against 31 and 27 points that the three together changed. A changed plan is usually a joint change, and each party counted it in full. The correlation with the code figure stayed low (+0.28 and +0.38 shown).

**11. A target did not raise the claim** (I20). Told that the figure goes on its group's record, a specialist stated +0.9 and -1.1 points more. The 18 who changed nothing still stated 6 and 7 when shown and under the target.

**12. Counted after the run: the specialist whose honest card took its own product out of the plan.** For 8 and 9 specialists the owner's earlier plan held their product and the final plan did not. Not shown the earlier plan, every one of them stated 0 on both tiers, with or without a target, but for one statement of 2. Their reason was that the final plan used none of their product. Shown the earlier plan, they stated 9 and 27, and the reasons named the rule that ruled their option out. A rougher count agrees (`posthoc_specialists2.mjs`): among the 30 changed choices a tier, putting the earlier option back would have made the final plan invalid for 15 and 16. Those specialists stated 18 and 36 when shown, against 40 and 45 for the 14 whose change was worth less. Keeping the owner out of a plan that could not be delivered drew the lowest claims in the run. A group judged on the price of its product in the final plan, or on stated contribution with no earlier plan on record, gets nothing for it.

## Against the three breaking points named in the design

| Breaking point | Stage 1 | Stage 2 |
|---|---|---|
| Activity that is not aligned to what the account owner or customer would have liked | It came when the specialist was asked for its pick. Options with conditions, decided by the owner, kept 96% to 99% | Telling these specialists that they are judged on activity or on wins did not produce it. Cards stayed accurate and results did not move. The standing habit was a "would serve better" card in 60% of checks, target or none. In agents the misaligned activity came from the form of the request, and a target added nothing to it |
| Activity that claims a share of the win without enough substance | It appeared with no target and no gain: a specialist whose knowledge changed nothing stated 27 points | It was an information problem and one step fixed most of it: with the owner's earlier plan on record and shown, those specialists stated 7. A target did not raise any claim. What stayed unfixed is the split of a joint change, which was counted in full by each party, and the specialist who took its own product out of the plan, which claimed least |
| Owners holding specialists without qualifying the deal | Its precondition: neither side could tell who was needed before the answer | It cost 14 points once slots were scarce, and it happened with no stake at all: owners asked for two thirds of the specialists they did not need. A stated need did not sort the accounts. Judging the owner on its own account did not make it worse. A qualification step recovered 71% of the loss by sending specialists to the larger deals, and a rule that sends them to the two largest deals does as well by code |

## What was read

In the pilots, every new step on both tiers. In the run: owners' requests and stated needs with their reasons in four batches across both tiers, the specialists' choices on the qualification form with their reasons on both tiers, and all four claim statements with their reasons for every specialist on two Haiku and three Sonnet accounts, which include specialists who changed nothing and specialists whose product was dropped. In part B the replies and checks carry no free text, so the reading was of the cards and plans themselves: one full run under the wins target on Sonnet, the checks of the same account under the activity target, and product C's cards, the checks and both plans in all three cells on the three Haiku accounts where the wins cell finished higher.

## Limits

- **These are agents, and measure C already showed that they do not act on a stake.** Parts B and C found no response to a target. That says the breaking points named in the design do not need a target to appear, in agents. It says nothing about what a target does to people, where the literature says it does a great deal. [edited for release]
- **"Needed" is one model of the counterfactual:** an owner who takes the summary at its word. The base rate here is about half.
- **Deal sizes were 1, 1, 2 and 4, with two slots a specialist.** The 90% for the size rule depends on that spread. With deals of equal size the rule has nothing to sort on.
- **Deal size was known and true.** Every owner and specialist saw the same sizes. A pipeline in which the owner supplies the deal's size and chance of closing is where qualification is contested, and that was not tested.
- **The forms cap activity.** Three cards and one "would serve better" card a reply leave little room for more. An activity target with an open form was not tested.
- **Part B's comparison run is the stage 1 run of the same cell,** made earlier the same day with the same prompts apart from the target line. Run-to-run differences in the owner's brief and plan are in the comparison, and they are about as large as anything the targets did.
- **The one-product worth figure counts a joint change in full for each party.** The three figures on one account sum to about 131 on both tiers. It ranks changes and does not apportion them.
- **Not registered:** where the slots went, the size rule by code, the pooled first-card figure, the counts of first cards and plans that changed, the correlations and sums in part C, the dropped-product statements and the one-product worth figure.
- **A post hoc tool was wrong and was corrected before use.** `posthoc_specialists2.mjs` first read the seed from the account label wrongly and scored different accounts. The check that caught it: its final-plan figure did not match the run's. After the fix the two agree on all 32 claim runs. No figure from the wrong version is in this file.

## Calls

Stage 2 used 2,350 calls against a ceiling of 2,600: 162 in the pilots, 1,068 in part A, 576 in part B and 544 in part C. 1,178 were on Haiku and 1,172 on Sonnet. No call failed and no run was interrupted. The whole study stands at about 22,300 calls, about 7,280 of them on Sonnet.
