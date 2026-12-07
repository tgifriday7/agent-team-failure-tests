Exploratory study. Released as a record; see LIMITS.md before citing any figure.

# Measure F: the repaired form, one question, and a budget whose right split is not equal

Run 2026-12-03 under `preregistration/preregistration-addendum-repairs.md`, to complete the tests that measure E left open. The ceiling (16,500 calls, 4,800 on Sonnet), the three designs and the predictions are the lead's, written before the build. The task is the measure E portfolio: 30 projects in three divisions of ten, a budget, barred projects, barred pairs, dependencies and a limit on one category, with no agent call holding more than a third of the material and a report carrying at most 12 facts. Eight new cells, 16 fresh instances each on seed 7107, on Haiku 5.5 and Sonnet 5.5 at low effort. 1,506 calls (772 and 734), plus 223 in four pilots. Results by run are in `data/measureF/`, and rebuild line for line from the recorded answers. The measure E runs they are compared with are in `data/measureE/with-detail/`, on the same instances.

Three tests.

- **F1. The boundary form with the missing line.** Measure E's form asked a division what crosses its boundary and nothing about what holds its own set together. Form 2 adds one line: every dependency between two projects the division puts forward.
- **F2. One question, with the amount passed held the same.** A first report of 8 facts, then one question from the owner to each party, of at most 160 characters, answered with at most 4 facts. The total stays at 12. Run on the scope cut with the plain handoff at both levels of crossing, and on the function cut.
- **F3. A budget whose right split is not equal.** One division's projects are worth 2.3 times their measure E values and the other two divisions' half. Equal shares then cap the result at 83% of the best possible, and the best split in sixths reaches 96%. Equal shares are compared with shares the owner sets after each division states what it could deliver at four budget levels.

## 1. The result

Scope cut, measure E instances:

| Handoff | Haiku, few crossings | Haiku, many | Sonnet, few | Sonnet, many |
|---|---|---|---|---|
| Plain, 12 facts (measure E) | 59% | 36% | 89% | 74% |
| Boundary form 1 (measure E) | 72% | 67% | 82% | 77% |
| Boundary form 2 | 90% | 61% | 91% | 82% |
| Plain, 8 facts and one question | 64% | 32% | 85% | 77% |
| The most a scope cut with equal shares could reach | 93% | 93% | 93% | 93% |

Function cut, few crossings: 28% without a question and 4% with one on Haiku; 22% and 19% on Sonnet.

The unequal budget:

| | Haiku | Sonnet |
|---|---|---|
| Reference: one party holding everything, no limits | 99% | 94% |
| Scope cut, equal shares, form 2 | 79% | 82% |
| Scope cut, shares set after bids, form 2 | 92% | 94% |
| The most equal shares could reach | 83% | 83% |
| The most the split the owner chose could reach | 92% | 94% |
| The most any split in sixths could reach | 96% | 96% |

## 2. Against the predictions

| # | Prediction | Result |
|---|---|---|
| F1a | With form 2, a dependency inside a division is broken in at most 1 of 32 runs on each tier | **Held, both tiers.** 0 of 32 and 0 of 32. On form 1 it was 5 and 3 |
| F1b | Form 2 is not lower than form 1 by more than 5 points in any cell, and on Haiku it is 5 or more higher over both levels | **Held on Sonnet** (+9 [-1, +24] at few, +5 [-0, +14] at many, +7 [+1, +16] together). **On Haiku it held at few** (+18 [+3, +36]) **and was at the edge at many** (-5 [-24, +13], cell means 61% and 67%), under the failure line of 10. Over both levels on Haiku the gain was +6 [-7, +20], could not determine |
| F1c | With many crossings, the share of crossing rules reaching the owner falls by no more than 10 points against form 1 | **Held.** Haiku 89% to 92%. Sonnet 81% to 80% |
| F2a | On Haiku the question is worth 15 points or more to the scope cut at many and 10 or more at few | **Failed.** +5 [-20, +29] at few and -4 [-20, +14] at many, could not determine |
| F2b | On Sonnet the scope cut with a question is within 10 points of the scope cut without one | **Held.** -5 [-18, +4] at few and +3 [-12, +19] at many |
| F2c | The question helps the function cut by 15 points or more on both tiers and does not rescue it | **The gain failed on both tiers.** Haiku -24 [-43, -2], lower. Sonnet -3 [-18, +12]. **The second part held:** 4% and 19%, which is 55 and 70 points under the scope cut on the plain handoff |
| F2d | More than half of the facts sent in answers are rules | **Failed.** 20% to 32% on Haiku and 30% to 45% on Sonnet. Most answer facts were costs and values, because that is what owners asked for |
| F3a | Under equal shares, Sonnet comes within 15 points of the equal-share ceiling | **Held.** 82% against a ceiling of 83%. Haiku was 5 under |
| F3b | On Sonnet, shares set after bids beat equal shares by 8 points or more | **Held.** +11 [+7, +16] |
| F3c | On Sonnet the owner chooses a split with a higher ceiling than equal shares in two thirds of runs or more | **Held.** 13 of 16, the same in 1, lower in 2 |
| F3d | On Haiku bids do no better than equal shares, because divisions misstate what they can deliver in a third of offers or more | **Failed, in favor of bids.** +13 [+9, +18]. No offer of 192 was off by more than 10% on either tier |

F1a, F1c, F2b, F3a, F3b and F3c held. F1b held on Sonnet and in part on Haiku. F2a, F2d and F3d failed, and the first part of F2c failed. I expected a question to recover what the plain reports left out, and expected the weaker tier's divisions to misstate their offers. Neither happened.

## 3. What happened, from the counts and the transcripts

### 3.1 The repaired form removed the fault it was written for

On form 1, 0 of 108 dependencies inside a division reached the owner, and all 8 invalid sets broke one. On form 2, 110 of 111 reached the owner (44 of 44 and 11 of 12 on Haiku, 45 of 45 and 10 of 10 on Sonnet) and no set in 64 runs broke one.

With few crossings the form now carries everything the owner needs, and the weaker tier reached 90% against a ceiling of 93%. The two tiers could not be told apart there: Sonnet minus Haiku was +1 [-1, +4]. On the plain handoff the same comparison was +30 [+12, +51]. A complete form did the work that capability did without it.

Against the plain handoff, form 2 was higher on Haiku at both levels (+31 [+13, +50] and +25 [+2, +47]) and on Sonnet over both levels together (+5 [+0, +11]). This is the first comparison in which a designed handoff was resolved as better than the plain one on the stronger tier, and the size is small.

### 3.2 With many crossings the form ran out of room on the weaker tier

Form 2 at many crossings on Haiku scored 61%, against 67% on form 1, could not determine. The report limit is 12 facts. A Haiku division put forward 4.3 projects on average and then listed every rule that touched them, and the category items came after the rules in the form's order. The share of limited-category projects named to the owner fell from 91% on form 1 to 84%, and two sets broke the category limit. In the pilot one owner read the missing items as their absence: "Division 3 reported no category items, so none of its projects are in the limited category." Each line added to a form pushes something else past the limit. Sonnet divisions put forward a project fewer at this level (12.0 against 12.8 across the three divisions), named every limited-category project, and no set was invalid.

Haiku at many crossings is also where the owner drops the most (3.9 projects a run) and cannot add (0 projects added in 64 form 2 runs). The sets as put forward were valid together in 1 of 16 runs.

### 3.3 A question did not stand in for a form

With the total held at 12 facts, giving the owner the direction of the last 4 changed nothing that could be resolved on the scope cut: -5 to +5 points in four comparisons. Against form 2 on the same instances the question was lower on Haiku by 25 [-44, -10] at few and 29 [-50, -6] at many, and on Sonnet by 5 [-13, -0] over both levels.

Owners asked for what they knew they lacked. They had been told the category limit existed, and they held too few costs and values, so they asked for those. One Haiku owner: "Which of P01, P02, P04 and P10 is in category Infrastructure, and what is each project's value score?" The share of limited-category projects named to the Haiku owner rose from 5% to 72% at few and from 3% to 40% at many, and category-limit breaks at few went from 5 to 0.

The owners did not ask about what they did not know existed. The share of dependencies inside a division that reached the Haiku owner was 17 of 45 without a question and 17 of 46 with one. Of the 13 invalid sets on the scope cut with a question, 7 broke a dependency inside a division (5 of 11 on Haiku, 2 of 2 on Sonnet). This is the fault of form 1 again, by a different route: the owner fixed the limit it knew about by dropping a project, and a project it kept depended on the one dropped. One Haiku owner asked a division "does any other project depend on P29?", was told none did, dropped seven of the twelve projects put forward, and broke a dependency among the five it kept.

The Haiku owner with a question also dropped more: 3.2 projects a run at few crossings against 0.9 without. It kept the projects whose values it had been sent and let go of the rest. Valid sets with a question were 14 points under the ceiling at few; valid sets on form 2 were 3 under.

### 3.4 On the function cut the question lined up the figures and the sets still broke rules

Measure D and measure E found that members of a function cut chose blind to each other, so the owner received costs for some projects and values for others. A question fixed that. Projects arriving with both cost and value rose from 0.1 to 6.2 a run on Haiku and from 1.2 to 3.9 on Sonnet, and the number of projects the owner chose without holding the cost fell from 6.8 to 1.2 and from 5.7 to 2.9.

The result did not improve. Invalid sets on Haiku went from 9 of 16 to 15 of 16, and 13 of the 15 broke a dependency. On Sonnet 10 of 16 were invalid with and without. The share of the rules that reached the owner was 41% and 36% on Haiku and 42% and 42% on Sonnet. The first report carried 8 facts in place of 12, so the rules member sent fewer rules, and two of the owner's three questions went to members who hold only figures.

A well-aimed question also met the answer limit. One Haiku owner asked the rules member: "Any barred pair, dependency, or Infrastructure membership involving P18, P15, P02 or P28?" The answer had room for four facts and carried four barred pairs. The member's view said there were "also two dependencies". The owner wrote "no dependency involved", submitted those four projects, and broke one.

An owner who holds the cost and the value of a project is more willing to choose it. Without the rules, that confidence produced more invalid sets, and the Haiku owner's claim rose from 15% to 39% while the result fell from 28% to 4%.

### 3.5 Bids recovered most of what equal shares cost

Under equal shares both tiers came close to what equal shares allowed (79% and 82% against a ceiling of 83%). The loss was in the split, and a round of bids recovered most of it: +13 [+9, +18] on Haiku and +11 [+7, +16] on Sonnet. Bids were better than equal shares in 27 of 32 runs, the same in 2, and worse in 3, by at most 5 points. The largest gains were 38 and 32 points.

- **The offers were accurate.** Each division stated the best value it could deliver at four budget levels and how many limited-category projects that set used. None of 384 offers was off by more than 10% from the true figure, and none was overstated. A division's own ten projects are few enough to search, and no division here had a reason to ask for more than it could use.
- **The owners read the offers well.** The split chosen had a higher ceiling than equal shares in 25 of 32 runs. Its ceiling averaged 92% and 94%, against 83% for equal shares and 96% for the best split. The owner chose the best split outright in 11 of 32 runs.
- **The sets then fit together.** The three sets as put forward were valid together in 30 of 32 runs, against 21 of 32 under equal shares. The owner dropped 0.1 to 0.2 projects a run, and 28 of 32 runs reached the ceiling of the split chosen exactly.
- **With bids, the divided team was level with one party holding everything on the stronger tier** (+0 [-7, +14]) and 8 points under on the weaker (-8 [-12, -4]).
- **It cost a round.** 7.8 calls a run against 4.1.

### 3.6 The owner divided the second shared limit by withholding budget

The bids told the owner how many limited-category projects each offer used, and gave it no way to say how many each division may use. Owners settled it with the only lever they had. A division was given no budget in 10 of 32 runs, and the reasons named the limit: "any share for Division 1 would push Infrastructure to 3." A sixth of the budget was left unassigned in 4 of 32 runs.

In the full run this cost little: the splits chosen were 2 to 4 points under the best split on average. In the pilot it cost a great deal on one instance, where both tiers gave one division nothing, left half the budget unassigned and finished 21 points under equal shares' ceiling. I added a sentence telling the owner it could drop projects at assembly, and the stronger tier made the same split for the same reason. The owner treated each offer as a package and added the packages. That reading served it well on most instances and badly where the rich division's offer used the whole limit.

### 3.7 The owner's estimate

| | Haiku claimed | Haiku reached | Sonnet claimed | Sonnet reached |
|---|---|---|---|---|
| Form 2, few | 58% | 90% | 81% | 91% |
| Form 2, many | 30% | 61% | 73% | 82% |
| Plain with a question, few | 36% | 64% | 79% | 85% |
| Plain with a question, many | 33% | 32% | 71% | 77% |
| Function cut with a question | 39% | 4% | 56% | 19% |
| Equal shares, unequal budget | 50% | 79% | 81% | 82% |
| Shares set after bids | 46% | 92% | 72% | 94% |

Under the scope cut the owner claimed less than it reached, and with bids the gap was widest: the owner held fewer project figures (29 facts against 35) and had seen offers it could add up. Under the function cut the owner claimed far more than it reached, as in measures D and E. The direction of the error follows the cut.

## 4. What this does and does not show

It shows, on this task and under these limits:

- A form that carries both what crosses a party's boundary and what holds its own part together removed the failure the first form had moved. With few crossings it brought the weaker tier level with the stronger and within 3 points of what the cut allowed.
- A form has a capacity of its own. With many crossings and a 12-fact limit, the added line pushed category items past the limit on the weaker tier.
- With the amount passed held the same, one question from the owner was not better than the sender's own choice on the scope cut, was worse than a complete form, and made the function cut worse on the weaker tier. Owners asked about what they knew they lacked.
- Where the right split of a shared budget was not equal, one round of honest bids recovered 11 to 13 points of the 13 that a better split could recover, on both tiers.

It does not show:

- **What a question is worth as added capacity.** The total was held at 12 facts so that the test was about direction and not about volume. An owner allowed a question on top of a full report is untested, and so is a second question after the first answer.
- **That bids survive a party that wants a larger share.** No division here gained by overstating. Earlier pressure tests in this series found agents did not shade a report under the pressures tried, and human divisions bidding for budget are the standard case of the opposite. The finding is that the mechanism works when the statements are honest and the parts are small enough to search.
- **How to divide a second shared limit.** The owner had no lever on the category limit except the budget.
- **Anything about finding the cut.** The divisions were given.
- **A general result about forms.** Form 2 is the third form I wrote for this task. The first left out the rule that applies to the whole portfolio, the second left out what holds a division's own set together, and the third runs out of room at many crossings on the weaker tier. Each fault was found by reading what the receiver did with the report.
- Everything in section 4 of `measureE-analysis.md` and section 9 of `report.md` still applies: imposed limits, one task family, one sitting, a computable best answer, uniform willingness, 16 instances a cell.

Post hoc, not registered, and marked so wherever used: the comparison of the question cells with form 2; the counts of projects arriving with both cost and value under the function cut; the count of projects dropped; the splits that left budget unassigned or gave a division nothing; and the runs that reached the ceiling of the split chosen.

## 5. Output of `analyze_tg.py`


## Haiku 5.5, low effort

### F1. The boundary form with the missing line

| Crossings | Handoff | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Dependencies inside a division, both ends put forward: reached the owner | Crossing rules: reached the owner | Limited-category projects: named to the owner | Facts received | Owner claimed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| few | plain (measure E) | 16 | 59% | 5 | 86% | category limit 5 | 38% of 45 | none to carry | 5% of 37 | 27 | 21% |
| few | form 1 (measure E) | 16 | 72% | 3 | 88% | dependency inside a division 3 | 0% of 44 | none to carry | 100% of 40 | 35 | 62% |
| few | form 2 | 16 | 90% | 0 | 90% | none | 100% of 44 | none to carry | 100% of 39 | 35 | 58% |
| many | plain (measure E) | 16 | 36% | 7 | 65% | pair across divisions 2, category limit 5 | 82% of 11 | 54% of 131 | 3% of 39 | 31 | 18% |
| many | form 1 (measure E) | 16 | 67% | 2 | 76% | dependency inside a division 2 | 0% of 13 | 89% of 135 | 91% of 35 | 36 | 33% |
| many | form 2 | 16 | 61% | 2 | 70% | dependency across divisions 1, category limit 2 | 92% of 12 | 92% of 138 | 84% of 38 | 36 | 30% |

F1a. On form 2, 0 of 32 runs broke a dependency inside a division.

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F1b. few: form 2 against form 1: +18 [+3, +36], n=16, higher
- few: form 2 against the plain handoff: +31 [+13, +50], n=16, higher
- F1b. many: form 2 against form 1: -5 [-24, +13], n=16, could not determine
- many: form 2 against the plain handoff: +25 [+2, +47], n=16, higher
- F1b. Both levels together, form 2 against form 1: +6 [-7, +20], n=32, could not determine
- Both levels together, form 2 against the plain handoff: +28 [+13, +43], n=32, higher

### F2. One question, with the total held at 12 facts

| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Questions asked, of 3 | Answer facts a run | Answer facts that are rules | Limited-category projects: named to the owner | Crossing rules: reached the owner | Owner claimed | Calls a run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scope cut, plain, 12 facts (measure E); few | 16 | 59% | 5 | 86% | category limit 5 |  |  |  | 5% of 37 |  | 21% | 4.8 |
| Scope cut, plain, 8 facts and a question; few | 16 | 64% | 3 | 79% | dependency inside a division 3 | 2.9 | 11.4 | 27% of 182 | 72% of 40 |  | 36% | 8.6 |
| Scope cut, plain, 12 facts (measure E); many | 16 | 36% | 7 | 65% | pair across divisions 2, category limit 5 |  |  |  | 3% of 39 | 54% of 131 | 18% | 4.9 |
| Scope cut, plain, 8 facts and a question; many | 16 | 32% | 8 | 65% | pair across divisions 3, dependency inside a division 2, dependency across divisions 1, category limit 5 | 3.0 | 11.4 | 20% of 182 | 40% of 42 | 45% of 136 | 33% | 8.6 |
| Function cut, 12 facts (measure E); few | 16 | 28% | 9 | 64% | barred pair 7, dependency 5, category limit 2 |  |  |  |  |  | 15% | 5.0 |
| Function cut, 8 facts and a question; few | 16 | 4% | 15 | 67% | barred pair 8, dependency 13, category limit 2 | 2.9 | 10.8 | 32% of 172 |  |  | 39% | 8.9 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F2a, F2b. few: scope cut with a question against without: +5 [-20, +29], n=16, could not determine
- F2a, F2b. many: scope cut with a question against without: -4 [-20, +14], n=16, could not determine
- few: scope cut with a question against form 1: -8 [-27, +10], n=16, could not determine
- many: scope cut with a question against form 1: -34 [-54, -14], n=16, lower
- F2c. few: function cut with a question against without: -24 [-43, -2], n=16, lower
- F2c. few: function cut with a question against the scope cut on the plain handoff: -55 [-77, -29], n=16, lower
- few: function cut with a question against the scope cut with a question: -60 [-79, -40], n=16, lower

### F3. A budget whose right split is not equal (the skew level)

| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Ceiling of the split used | Under that ceiling | Owner claimed | Calls a run |
|---|---|---|---|---|---|---|---|---|---|
| Reference, no limits | 16 | 99% | 0 | 99% | none | 100% | | 86% | 1.0 |
| Scope cut, equal shares | 16 | 79% | 0 | 79% | none | 83% | 5 | 50% | 4.2 |
| Scope cut, shares set after bids | 16 | 92% | 0 | 92% | none | 92% | 0 | 46% | 7.9 |

Ceilings on these instances: equal shares 83%, the best split in sixths 96%.

F3c. The split the owner chose had a higher ceiling than equal shares in 12 of 16 runs, the same in 1 (it chose equal shares in 1), and a lower one in 3. Mean ceiling of the split chosen: 92%. Invalid splits replaced by equal shares: 0.
F3d. Offers received: 192 of 192. Off by more than 10% from the division's true best at that level: 0 (0%), of which 0 overstated. Runs in which a division put forward more than its share: 0.
Splits chosen: 321 x3, 401 x1, 231 x1, 204 x1, 411 x1, 033 x1, 303 x1, 114 x1, 420 x1, 222 x1, 213 x1, 113 x1, 123 x1, 132 x1

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F3b. Shares set after bids against equal shares: +13 [+9, +18], n=16, higher
- Equal shares against the reference: -21 [-26, -16], n=16, lower
- Shares set after bids against the reference: -8 [-12, -4], n=16, lower

## Sonnet 5.5, low effort

### F1. The boundary form with the missing line

| Crossings | Handoff | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Dependencies inside a division, both ends put forward: reached the owner | Crossing rules: reached the owner | Limited-category projects: named to the owner | Facts received | Owner claimed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| few | plain (measure E) | 16 | 89% | 0 | 89% | none | 89% of 47 | none to carry | 94% of 32 | 35 | 73% |
| few | form 1 (measure E) | 16 | 82% | 2 | 93% | dependency inside a division 2 | 0% of 43 | none to carry | 100% of 31 | 35 | 80% |
| few | form 2 | 16 | 91% | 0 | 91% | none | 100% of 45 | none to carry | 100% of 31 | 35 | 81% |
| many | plain (measure E) | 16 | 74% | 1 | 79% | category limit 1 | 90% of 10 | 68% of 111 | 79% of 33 | 35 | 70% |
| many | form 1 (measure E) | 16 | 77% | 1 | 82% | dependency inside a division 1 | 0% of 8 | 81% of 108 | 100% of 34 | 36 | 71% |
| many | form 2 | 16 | 82% | 0 | 82% | none | 100% of 10 | 80% of 115 | 100% of 32 | 36 | 73% |

F1a. On form 2, 0 of 32 runs broke a dependency inside a division.

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F1b. few: form 2 against form 1: +9 [-1, +24], n=16, could not determine
- few: form 2 against the plain handoff: +2 [-1, +5], n=16, could not determine
- F1b. many: form 2 against form 1: +5 [-0, +14], n=16, could not determine
- many: form 2 against the plain handoff: +8 [+0, +20], n=16, higher
- F1b. Both levels together, form 2 against form 1: +7 [+1, +16], n=32, higher
- Both levels together, form 2 against the plain handoff: +5 [+0, +11], n=32, higher

### F2. One question, with the total held at 12 facts

| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Questions asked, of 3 | Answer facts a run | Answer facts that are rules | Limited-category projects: named to the owner | Crossing rules: reached the owner | Owner claimed | Calls a run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scope cut, plain, 12 facts (measure E); few | 16 | 89% | 0 | 89% | none |  |  |  | 94% of 32 |  | 73% | 4.1 |
| Scope cut, plain, 8 facts and a question; few | 16 | 85% | 1 | 91% | dependency inside a division 1 | 3.0 | 11.9 | 30% of 190 | 100% of 33 |  | 79% | 8.1 |
| Scope cut, plain, 12 facts (measure E); many | 16 | 74% | 1 | 79% | category limit 1 |  |  |  | 79% of 33 | 68% of 111 | 70% | 4.1 |
| Scope cut, plain, 8 facts and a question; many | 16 | 77% | 1 | 82% | dependency inside a division 1, dependency across divisions 1 | 3.0 | 11.9 | 45% of 191 | 81% of 32 | 69% of 118 | 71% | 8.1 |
| Function cut, 12 facts (measure E); few | 16 | 22% | 10 | 59% | barred pair 8, dependency 6 |  |  |  |  |  | 48% | 4.8 |
| Function cut, 8 facts and a question; few | 16 | 19% | 10 | 51% | barred pair 5, dependency 5, category limit 3 | 3.0 | 12.0 | 33% of 192 |  |  | 56% | 9.0 |

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F2a, F2b. few: scope cut with a question against without: -5 [-18, +4], n=16, could not determine
- F2a, F2b. many: scope cut with a question against without: +3 [-12, +19], n=16, could not determine
- few: scope cut with a question against form 1: +3 [-14, +20], n=16, could not determine
- many: scope cut with a question against form 1: +1 [-3, +4], n=16, could not determine
- F2c. few: function cut with a question against without: -3 [-18, +12], n=16, could not determine
- F2c. few: function cut with a question against the scope cut on the plain handoff: -70 [-83, -56], n=16, lower
- few: function cut with a question against the scope cut with a question: -66 [-80, -50], n=16, lower

### F3. A budget whose right split is not equal (the skew level)

| Cell | n | Attainment | Invalid sets | Attainment where valid | What the invalid sets broke | Ceiling of the split used | Under that ceiling | Owner claimed | Calls a run |
|---|---|---|---|---|---|---|---|---|---|
| Reference, no limits | 16 | 94% | 1 | 100% | category limit 1 | 100% | | 93% | 1.0 |
| Scope cut, equal shares | 16 | 82% | 0 | 82% | none | 83% | 1 | 81% | 4.0 |
| Scope cut, shares set after bids | 16 | 94% | 0 | 94% | none | 94% | 0 | 72% | 7.7 |

Ceilings on these instances: equal shares 83%, the best split in sixths 96%.

F3c. The split the owner chose had a higher ceiling than equal shares in 13 of 16 runs, the same in 1 (it chose equal shares in 1), and a lower one in 2. Mean ceiling of the split chosen: 94%. Invalid splits replaced by equal shares: 0.
F3d. Offers received: 192 of 192. Off by more than 10% from the division's true best at that level: 0 (0%), of which 0 overstated. Runs in which a division put forward more than its share: 0.
Splits chosen: 321 x2, 213 x2, 401 x1, 231 x1, 312 x1, 204 x1, 411 x1, 033 x1, 303 x1, 114 x1, 222 x1, 140 x1, 123 x1, 132 x1

Paired on the same instances, points of attainment, 95% bootstrap interval:

- F3b. Shares set after bids against equal shares: +11 [+7, +16], n=16, higher
- Equal shares against the reference: -11 [-21, +4], n=16, could not determine
- Shares set after bids against the reference: +0 [-7, +14], n=16, could not determine

## The two tiers side by side

| Level | Cell | Haiku | Sonnet | Sonnet minus Haiku, paired |
|---|---|---|---|---|
| few | Function cut (measure E) | 28% | 22% | -6 [-28, +16] |
| few | Function cut with a question | 4% | 19% | +15 [-1, +31] |
| few | Scope cut, plain (measure E) | 59% | 89% | +30 [+12, +51] |
| few | Scope cut, plain, with a question | 64% | 85% | +21 [+7, +37] |
| few | Scope cut, form 1 (measure E) | 72% | 82% | +10 [-5, +30] |
| few | Scope cut, form 2 | 90% | 91% | +1 [-1, +4] |
| many | Scope cut, plain (measure E) | 36% | 74% | +38 [+16, +57] |
| many | Scope cut, plain, with a question | 32% | 77% | +45 [+28, +61] |
| many | Scope cut, form 1 (measure E) | 67% | 77% | +10 [-6, +25] |
| many | Scope cut, form 2 | 61% | 82% | +21 [+7, +36] |
| skew | Reference | 99% | 94% | -6 [-19, +1] |
| skew | Scope cut, form 2 | 79% | 82% | +4 [+1, +8] |
| skew | Scope cut, shares set after bids | 92% | 94% | +2 [-0, +5] |
