Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 05:44:08 +0000; SHA-256 of the original at that commit: d65d611fc2a0f939f8c87c3bea77a0e3ce64756ffda00426da6b7b923c597ec1.

Run 2026-12-03. Result: F1a, F1c, F2b, F3a, F3b and F3c held; F1b held on the stronger tier and in part on the weaker; F2a, F2d and F3d failed; F2c failed in its first part and held in its second. See `analysis/measureF-analysis.md`.

Set in outline on 2026-12-03: raise the call ceiling and continue the tests not yet completed [edited for release]. The ceiling, the three designs, the cells and the predictions below were written by the lead after that and before any build or run.

Built 2026-12-03 after the predictions were committed, in `harness/run_workflow.js`, and checked with stand-in agents. Every earlier condition's prompts were confirmed unchanged (735 compared), and the measure E results rebuild line for line from the recorded answers. Details fixed at build. For the unequal budget, one division's project values are multiplied by 2.3 and the other two divisions' by 0.5; the rules and the barred projects are those of the "few" level. On the 16 run instances the best result reachable under equal shares averages 83% of the best possible (62% to 99%), and the best split in sixths reaches 96%. I first set the factors at 1.6 and 0.7, which left the equal split at 89% and too little for a better split to recover. In the bid cell an offer is kept only if it names one of the four budget levels; a split that does not add up falls back to equal shares and is counted; a division given no share is not called.

One change made in the pilot, 2026-12-03, before any run that counts. The first pilot (two instances of every new cell on each tier, seed 9801, 191 calls, saved as `data/pilot/f-pilot-haiku.json` and `f-pilot-sonnet.json`) was read at the transcript level. The question round and form 2 behaved as designed. In the bid cell, on one of the two instances the owner on both tiers gave one division nothing and left half the budget unassigned, reasoning that the offers together would break the category limit. The owner had not been told at that step that divisions decide afresh within their shares and that it may drop projects when it assembles, which it is told at the assembly step. That is a fault in my prompt: the same party did not know its own later step. One sentence was added to the allocation prompt saying so. No other line of the harness changed.

The second pilot (the bid cell only, the same two instances on each tier, 32 calls, saved as `f-pilot2-haiku.json` and `f-pilot2-sonnet.json`) was read the same way. With the process stated, the owner on the stronger tier made the same split for the same reason: "Division 1 is excluded because every one of its offers uses Infrastructure, which would break the cap." The owner on the weaker tier assigned five sixths and gave one division nothing. This is now the owner's choice and the full run will count it: the bids show the owner a second shared limit, the category limit, and give it no way to divide that limit except by withholding budget. Three other things were seen that the full run will count. On form 2, a division that puts forward five or six projects and lists every rule that touches them reaches the 12-fact limit before the category items, and one owner then read the missing category items as "none of its projects are in the limited category" and broke the limit. With a question, owners asked each division for more than four facts can carry (cost, value and category for four or five projects), so the answer is a second forced selection. And the reference party, holding everything, broke a dependency in one of four runs on the unequal budget. The harness was not changed after this pilot. The four pilots used 223 calls. The full run is 16 fresh instances a cell on seed 7107.

# R9 addendum: three follow-ons to the cut (measure F)

Written 2026-12-03, before any of it was built. An addendum to
`preregistration/preregistration.md`, whose sections 3 and 12 still govern, and a
follow-on to `preregistration/preregistration-addendum-cut.md` (measure E).

## 1. The ceiling

The registered ceiling was 14,000 team-agent calls, at most 3,500 on
the stronger tier. The run stands at about 13,850 and about 3,050.
**The new ceiling is
16,500 calls, at most 4,800 on the stronger tier.** That figure is the
lead's, sized to the three tests below (about 1,950 calls with pilots)
with about 700 left over. [edited for release]

## 2. Why these three

Measure E ended with three things named as untested:

1. The boundary form left out which of a division's own projects
   depend on which, and every invalid set on the form came from that.
   The repair is one more line. It has not been run.
2. No party could ask another a question. Every handoff was one
   report, one way.
3. Value added up across divisions, and the budget was split in equal
   shares. Nothing tested a case where one division's best choice
   depends on what the others can do.

Other tests named earlier in the run (the kit on the stronger tier,
harder pressure on agents, a shared sending rule for the function cut,
mixed teams of people and agents) are not in this addendum.

## 3. Test F1: the boundary form with the missing line

The measure E task, instances and limits (seed 7107, 16 instances, few
and many crossings, both tiers). One new cell at each level: the scope
cut with **boundary form 2**, which is the measure E form with one item
added after the crossing rules: every dependency between two projects
the division puts forward. Compared, on the same instances, with the
measure E runs of the plain handoff and the first form.

| # | Prediction | What would count against it |
|---|---|---|
| F1a | With form 2, a dependency inside a division is broken in at most 1 of 32 runs on each tier. On form 1 it was 5 and 3 | 3 or more on either tier |
| F1b | Form 2 is not lower than form 1 in any of the four cells by more than 5 points, and on the weaker tier it is 5 points or more higher taken over both levels | Lower by 10 or more in any cell. The added line crowds out something that mattered more |
| F1c | With many crossings, the share of crossing rules that reaches the owner falls by no more than 10 percentage points against form 1 | A fall of 20 or more |

## 4. Test F2: one question, with the amount passed held the same

A question round adds to what is passed. To keep that from being the
whole result, the total stays at 12 facts a sender: **8 in the report
and 4 in the answer to the owner's question.** Senders are told this
before they report. The owner reads the three reports, writes one
question to each sender (at most 160 characters), and each sender
answers with up to 4 facts of the same fixed form. The owner then
decides, with up to two turns as before. An owner may leave a question
blank, and that sender then sends nothing more.

Three cells, 16 instances, both tiers, on the measure E instances:

| Cell | Compared with (measure E, 12 facts, no question) |
|---|---|
| Scope cut, plain handoff, with a question; few crossings | Scope cut, plain handoff, few |
| Scope cut, plain handoff, with a question; many crossings | Scope cut, plain handoff, many |
| Function cut with a question; few crossings | Function cut, few |

The function cut is run at "few" because its measure E result there
(28% and 22%) is close to its results in measure D, and its result at
"many" on the stronger tier (4%) may be a low draw.

| # | Prediction | What would count against it |
|---|---|---|
| F2a | On the weaker tier the question is worth 15 points or more to the scope cut at "many" and 10 or more at "few". The owner asks which projects are in the limited category and what links to other divisions, which is what the plain reports left out | Under 5 at "many" |
| F2b | On the stronger tier the scope cut with a question is within 10 points of the scope cut without one, at both levels. There is little left to recover, and a first report of 8 facts may cost something | A gain of 15 or more, or a loss of 15 or more |
| F2c | The question helps the function cut by 15 points or more on both tiers and does not rescue it: it stays under 50% and 20 points or more under the scope cut on the plain handoff at the same level | Within 10 points of the scope cut. Then asking, and not the cut, was what the function cut lacked |
| F2d | More than half of the facts sent in answers are rules (a barred project, a barred pair, a dependency, a category or the category limit) and under half are figures | Under a third are rules |

F2c is the one that bears most on design [edited for release]. Measure E said the
cut decides. If a single question closes most of that gap, the finding
is about one-way reporting and not about where the cut falls.

## 5. Test F3: a budget whose right split is not equal

A third level of the task, "skew". It has the projects, costs, barred
projects and rules of the "few" level, so nothing crosses the cut
except the budget and the category limit. The values are changed: one
division's projects are worth more and the other two's less, by
factors set at build so that **equal budget shares cap the result at
between 70% and 88% of the best possible.** That range is a setting,
fixed before any run and reported. Which division is the rich one
varies by instance and is not told to anyone.

| Cell | What it is |
|---|---|
| Reference | One party holding everything, no limits |
| Scope cut, equal shares | As in measure E, with boundary form 2 |
| Scope cut, shares set after bids | Each division first tells the owner what it could deliver at each of four budget levels (one, two, three and four sixths of the whole budget): the total value of its best valid set at that level and how many limited-category projects that set uses. The owner sets the three shares in sixths. Each division then decides within its share and reports on boundary form 2, and the owner assembles |

Measured by code, beside attainment: the ceiling under equal shares,
the ceiling under the best split in sixths, the ceiling under the
split the owner chose, and how far each division's stated values were
from the true best at each level.

| # | Prediction | What would count against it |
|---|---|---|
| F3a | Under equal shares, teams on the stronger tier come within 15 points of the equal-share ceiling. The cut costs what the ceiling says it costs and little more | More than 25 points under |
| F3b | On the stronger tier, setting shares after bids beats equal shares by 8 points or more | Bids lower than equal shares. The extra round costs more than the better split returns |
| F3c | On the stronger tier the owner chooses a split with a higher ceiling than the equal split in two thirds of runs or more | Under half |
| F3d | On the weaker tier bids do no better than equal shares (within 10 points either way), because divisions misstate what they can deliver: their stated values are off by more than 10% in a third of offers or more | Bids better by 15 or more on the weaker tier |

## 6. Cost

| Test | Calls a run | Runs | Calls |
|---|---|---|---|
| F1 | about 4.3 | 2 cells, 16 instances, 2 tiers | about 275 |
| F2 | about 8.7 | 3 cells, 16 instances, 2 tiers | about 835 |
| F3 | 1, about 4.3 and about 8.7 | 3 cells, 16 instances, 2 tiers | about 450 |
| Pilots: two instances of every new cell on each tier, read at the transcript level, with allowance for one repeat | | | up to 390 |

About 1,950 calls, about half on the stronger tier. That takes the run
to about 15,800 of 16,500 and about 4,025 of 4,800.

## 7. Limits known in advance

- **F1 and F2 reuse the measure E instances and compare with runs made
  earlier the same day.** The harness and the models are the same. The
  comparison is paired by instance and is not run side by side.
- **F2 holds the total at 12 facts.** That is the clean test of
  asking. It understates what a question is worth in real work, where
  asking also adds to what is passed.
- **F2 allows one question, one answer.** It is not a conversation.
- **F3 is one kind of dependence between divisions:** a shared budget
  whose best split is unequal. It does not test a case where one
  division's projects are worth more because of what another division
  approves.
- **F3's bids are honest by default.** No division has a stake in a
  larger share. Measure C found that these agents do not act on one.
  With people, bids for budget are where shading is expected.
- Everything in section 8 of the measure E addendum and section 9 of
  `report.md` still applies: imposed limits, one task
  family, one sitting, a computable best answer, uniform willingness,
  a cut that is given.
