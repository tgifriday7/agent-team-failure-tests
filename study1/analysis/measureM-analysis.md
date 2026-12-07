Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure M.

# Measure M: which seat needs the stronger model

Run 2026-12-04 under `preregistration/preregistration-addendum-levers.md`, section 3, and its deviations 1 and 2. Three parts. In each, one seat is given the other tier's model and everything else is held. The weaker model is Haiku 5.5 and the stronger is Sonnet 5.5, both at low effort.

675 scored calls and 8 pilot calls, none failed, none carried a relayed chat line. Raw output: `data/measureL/analysis-output.txt` (the script covers both measures) and `data/measureM/posthoc-output.txt` (not registered). Scripts: `harness/analyze_levers.py`, `posthoc_levers.py`.

## Part A: a relay of three desks

The split-context pipeline of round 1 and tier 2: desk 1 chooses three stages from its catalogs, desk 2 chooses the other three from its own, and the last desk submits. A separate step decides whether to work another round. 16 instances, three rounds allowed. In the mixed cells the deciding step stays on the weaker model.

| Seats | Result | Valid plans | Rounds worked | Round 1 result |
|---|---|---|---|---|
| Every seat weaker | 57% | 10 of 16 | 1.19 | 50% |
| Stronger at desk 1 only | 84% | 14 of 16 | 1.19 | 66% |
| Stronger at desk 2 only | 62% | 11 of 16 | 1.19 | 55% |
| Stronger at the last desk only | 73% | 13 of 16 | 1.19 | 68% |
| Every seat stronger (rerun, no relayed line) | 97% | 16 of 16 | 2.44 | 90% |
| Every seat stronger (tier 2, carried a relayed line) | 96% | 16 of 16 | 2.69 | |

**M1 held.** Every seat stronger minus every seat weaker: +40.0 [+19.1, +62.4].

**M2 failed.** It said no one placement would recover more than half the gap. The stronger model at desk 1 alone recovered 27.4 points [+2.9, +51.8], which is 69% of it. The last desk alone recovered 16.8 [0.0, +35.9], 42%. Desk 2 alone recovered 5.0 [-3.2, +18.2], 12%. Every single placement still finished under every seat stronger: by 12.6 [-28.7, -0.8], 23.3 [-41.4, -7.5] and 35.0 [-56.1, -15.6].

**M3, the marked guess, was wrong.** Desk 2 was guessed to recover the most and recovered the least. Desk 1 minus desk 2 was +22.4 [-1.2, +46.4], so the order between them is suggested and not established.

**The relayed line did not move the stronger tier's result.** The rerun without it scored 97% against tier 2's 96% on the same instances, +0.2 [-1.3, +1.7].

**What desk 1 does, read from the hand-offs (not registered).** All 16 first-round hand-offs from the weaker desk 1 open with one chosen set of three options. When that set spends too much, desk 2 holds the later catalogs and cannot reopen the choice, and the run ends with nothing submitted (4 of 16) or an invalid plan (2 of 16). A typical desk 2 reply: "no plan that stays within budget can be completed from the stages I was given." The stronger desk 1 named about twice as many alternative sets (5.3 against 2.7 by a pattern count) and said what each would leave for the later stages. Several said so in terms: "I did not lock one triple, because the best choice depends on the Staffing, Rollout and Support catalogs I have not seen." With that hand-off no run ended with nothing submitted.

**A stronger desk 1 made a new failure.** In 5 of its 16 first rounds the last desk submitted only three choices. Desk 1 had left the choice open, the weaker desk 2 returned its own three stages and named the front it preferred in prose, and the weaker last desk copied the short list. Three of the five were repaired in a second round and two were not. A seat that hands over options needs the seats after it to know that a choice is still theirs to make.

**Much of the gap is the step that decides whether to keep working.** Weaker runs stopped after 1.19 rounds on average and stronger runs worked 2.44. After one round the cells stood at 50%, 66%, 55%, 68% and 90%. On first rounds alone no single placement recovered more than 18 of the 40 points, and desk 1 and the last desk were level. Desk 1's final lead came from three runs where the weaker deciding step chose a second round and the second round succeeded. The registration kept the deciding step on the weaker model in the mixed cells, so this measure cannot say what a stronger deciding step alone would do.

## Part B: the cut by scope with a plain report

The team reports recorded on one tier in measures G and E were given, word for word, to a fresh owner on the other tier.

| Teams | Owner | Staged plan | Valid | Portfolio, few crossings | Valid |
|---|---|---|---|---|---|
| weaker | weaker | 68% | 12 of 16 | 59% | 11 of 16 |
| weaker | stronger | 68% | 12 of 16 | 59% | 10 of 16 |
| stronger | weaker | 85% | 15 of 16 | 83% | 16 of 16 |
| stronger | stronger | 85% | 15 of 16 | 89% | 16 of 16 |

**M4 held on both tasks.** On the portfolio, stronger teams with the weaker owner recovered 24.1 points [+7.4, +42.2] of the 30.4-point gap, 79%. Weaker teams with the stronger owner recovered -0.3 [-6.8, +5.9]. The difference between the two mixed cells was +24.4 [+6.6, +43.6]. On the staged plan the gap was 17.0 points and the teams' tier accounted for all of it: +17.0 [+0.3, +35.0] against 0.0. The interval cleared there too, which the registration did not expect.

**The owner's tier changed almost nothing (not registered).** On the staged plan the owner on the other tier reached the same score as the owner on the reports' own tier on 15 of 16 and 16 of 16 instances. On the portfolio it was 8 of 16 with stronger reports and 14 of 16 with weaker ones, and a stronger owner added 6.3 points to stronger reports [-1.3, +16.1]. Weaker reports gave 4 to 6 invalid plans whichever owner read them. Stronger reports gave 0 or 1.

## Part C: the leader who writes the objective and the owner who reads it

Measure K's 32 accounts. The leader's text recorded on one tier was given to an owner on the other.

| Leader | Owner | Number-only brief | Price, share of budget | Brief with the reason |
|---|---|---|---|---|
| weaker | weaker | 95% | 0.92 | 97% |
| stronger | weaker | 82% | 0.97 | 98% |
| weaker | stronger | 85% | 0.96 | 97% |
| stronger | stronger | 80% | 0.97 | 97% |

**M5 held on its numbers, with one of the two clear.** Given the stronger leader's text, the weaker owner lost 13.0 points [-19.0, -7.5]. Given the weaker leader's text, the stronger owner gained 4.7 [-1.5, +10.8]. Both are 4 points or more, as predicted, and the second does not clear its interval.

**The two seats do not add (not registered).** The stronger leader's text took the weaker owner almost all the way down to the stronger owner's result (82% against 80%, a difference of 1.5 [-4.8, +7.2]). The weaker leader's text did not bring the stronger owner up to the weaker owner's result: the stronger owner scored 9.8 points lower on the same text [-15.9, -3.7]. Measure K found that the stronger leader's number-only texts told the owner that customer fit does not count, and that the weaker leader's texts restated the bookings objective and dismissed nothing. A text that dismisses the customer's needs lowers either owner. A text that only names the number lowers the stronger owner, which reads it as an instruction to take price, and leaves the weaker owner about where it was.

**M6 held.** With the reason in the leader's brief, all four pairings finished at 97% or 98%. Neither seat's tier mattered once the reason was in the text.

## What measure M says

In all three parts the seat that mattered most was the seat that first shapes what the others work from: desk 1 in the relay, the teams that write the reports, the leader who writes the objective. A stronger model in the seat that reads, assembles or submits changed little when what it was handed was poor, and it was not needed when what it was handed was good.

There are two cautions. A stronger first seat helps partly by leaving choices open, and the seats after it must be able to take that up. And on the objective, the stronger model was the more obedient reader of a bare number: a better reader made a narrow objective cost more.

## Limits

One task for each part, 16 instances or 32 accounts, two models from one maker at low effort. "Stronger" and "weaker" are two model tiers and say nothing about a skilled and an unskilled person. Part A's mixed cells keep the deciding step on the weaker model, as registered, and that step carries a large share of the gap. Parts B and C reuse recorded reports and texts, so each mixed cell is one fresh owner call on fixed input. The count of alternative sets in desk 1's hand-off is a pattern match and the description of the hand-offs is the lead's reading of the 16 first-round hand-offs in each of two cells.
