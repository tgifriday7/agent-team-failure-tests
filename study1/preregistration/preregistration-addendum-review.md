Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 09:58:48 +0000; SHA-256 of the original at that commit: eb50675b3cd920d2f1aa6c3599d96a2a3cdb1b1f5a7cde26fa4b4517d0fd02bc.

Written to test whether the cut by specialty in the earlier tests was realistic. The lead judged it unfair to specialty in three ways and proposed one further test, specialty with draft and review [edited for release]. The ceiling, the cells and the predictions below were written by the lead before any build or run.

# R9 addendum: the cut by function, with draft and review (measure H)

**Result (2026-12-03): all seven predictions held.** Draft and review
lifted the function cut by 32 to 60 points on two tasks and two tiers.
The same rounds without the draft did not. The scope cut stayed 19 to
30 points ahead for a third of the calls, and one review of the
assembled draft took it to its ceiling. Analysis:
`analysis/measureH-analysis.md`.

Written 2026-12-03, before the cells were built. An addendum to
`preregistration/preregistration.md`, whose sections 3 and 12 still govern, and a
follow-on to `preregistration/preregistration-addendum-cut.md` (measure E) and
`preregistration/preregistration-addendum-second-task.md` (measure G).

## 1. Why this is the next test

In measures D to G the cut by function worked one way. Each specialist
sent one short report, blind, to an owner who held nothing, and the
owner decided. It kept 0% to 28% of the result. Functions in a real
organization seldom work that way. Someone drafts, and each function
says what the draft breaks. A reviewer shown a draft has far less to
send than a specialist asked for everything that might matter. If
that closes the gap, "cut by scope, not by function" is a finding
about a bad way to run functions and no more.

Two of the three ways the earlier test was unfair are not addressed
here: the specialists still have no expertise that the scope teams
lack, and the tasks still have a clean cut by scope.

## 2. The questions

1. How much of the function cut's loss does draft and review recover,
   under the same limits?
2. Is it the draft that does it, or the extra rounds?
3. Does it reach the cut by scope, and at what effort?
4. Given the same chance to review, what does the cut by scope do?

## 3. What is run

On the 16 staged-plan instances of measure G (seed 7207) and the 16
portfolio instances of measures E and F with few crossings (seed
7107), on both tiers at low effort. Every new cell is compared with
the earlier cells on the same instances.

| Cell | Task | What it is | Calls a run |
|---|---|---|---|
| Function cut, draft and review | Both | Each of three specialists reports once, as before. The owner drafts. Each specialist then sees the draft and reports again, the owner revises, and that is done a second time | 12 |
| Function cut, the same rounds, no draft shown | Staged plan | The same steps and the same number of reports. The specialists are not shown the draft and are asked for what they have not yet sent | 12 |
| Scope cut, complete form, one review | Staged plan | The scope cut of measure G on the complete form. The owner assembles a draft, each team sees it and reports again, and the owner decides | 8 |

The limits are unchanged. No call holds more than a third of the
material, and a report carries at most 12 facts of the fixed form. Two
things follow for a test with rounds, and both apply to every new
cell:

- **The owner's memory is held to the same limit.** Between steps the
  owner keeps its draft and a note to itself of at most 12 facts in
  the report form. It does not keep earlier reports.
- **A specialist or team sees its own earlier reports,** so that it
  need not repeat them. A draft is a list of chosen options or
  projects and carries no figures.

The second cell is the control. It has the same calls, the same
number of facts passed and the same owner. The only difference is
whether the specialists see the draft.

A two-instance pilot of every cell on each tier is read at the
transcript level before the run.

## 4. What is measured

Attainment, validity, what an invalid result broke, the owner's
claim and calls, as before. Added, by code:

- the result at each owner step: the first draft, the revision, the
  final;
- at each review, how many barred pairs, unmet dependencies and
  unacceptable choices the draft held, and how many of those the
  reviews named;
- at each review, for how many of the draft's choices a cost was
  sent.

## 5. Predictions, written before the cells were built

| # | Prediction | What would count against it |
|---|---|---|
| H1 | On the staged plan, draft and review lifts the function cut by 30 points or more over the one-report function cut on both tiers | Under 15 points on either tier |
| H2 | The draft does it, not the rounds: draft and review beats the same rounds without the draft by 20 points or more on both tiers | Within 10 points on either tier |
| H3 | It still falls short of the scope cut at one round: 15 points or more under the scope cut with the complete form on both tiers, at three times the calls | Within 5 points, or above, on either tier |
| H4 | Valid plans rise at each owner step on both tiers, and at least half the final plans are valid on the stronger tier | No rise from the revision to the final on either tier, or fewer than 6 of 16 valid on the stronger |
| H5 | A reviewer shown a draft reports what it breaks: 80% or more of the barred pairs and unacceptable options in a draft are named in that round's reviews, on both tiers | Under 50% on either tier |
| H6 | One review fixes the scope cut's clashes: valid plans in at least 15 of 16 runs on both tiers, and a result within 6 points of the scope cut's ceiling | Fewer valid plans than without the review on either tier |
| H7 | On the portfolio, draft and review lifts the function cut by 25 points or more on both tiers and stays 15 or more under the scope cut with form 2 | Under 10 points of lift on either tier, or within 5 points of form 2 on either tier |

H1, H2 and H7 ask whether the earlier function cut understated what
functions can do. I expect that it did. H3 and the second half of H7
ask whether the scope cut is still ahead once functions work the way
they do in practice. Those are the two I am least sure of, most of
all on the portfolio, where an owner can settle a broken rule by
dropping a project.

If H3 and the second half of H7 fail, the report's advice changes
from "cut by scope" to "cut by scope, or run functions as review of a
draft", with the cost in calls beside each. If they hold, the advice
stands and gains a line on what review is worth where the work is
already divided by function.

## 6. Cost and ceiling

About 1,020 calls for the staged plan, 380 for the portfolio, and 300
for pilots and one repeat pilot: about 1,700, of which about 850 on
the stronger tier. The run stands at about 16,090 calls and about
4,140 on the stronger tier. The ceiling is raised to 18,000 calls and
5,200 on the stronger tier. These figures are the lead's. [edited for release]

## 7. Limits known in advance

- **Specialists still have no expertise.** A function here holds one
  kind of fact and is no better than anyone else at using it. The
  benefit a real function brings is still set to zero.
- **The scope teams are still perfect generalists,** and both tasks
  still have a clean cut.
- **Two review rounds, fixed.** A real review runs until it is done.
- **The owner's 12-fact note is my design.** A different memory rule
  would give a different result, most of all in the control.
- **The control is run on one task.**
- Everything in section 8 of the measure G addendum still applies.

## 8. Build note (2026-12-03, before any agent call)

- **The steps.** Every owner step returns its draft and a note to
  itself in the report form, cut to 12 facts by the same code that
  cuts a report. The final step returns the decision only. The
  specialists and teams are told at the start how the work runs, and
  at each later round are shown their own earlier reports and told
  that the owner may no longer hold them.
- **What a reviewer is asked.** "Write your report on this draft:
  what in your material bears on it. Put first anything that makes
  the draft invalid, then what would make it better." A scope team is
  also told it may change its own choices within its share. In the
  control the specialists are asked for "a further report" and are
  not shown the draft.
- **The first report under the scope cut** is the complete form of
  measure G, unchanged.
- **Stand-ins** (code in place of agents) ran every cell end to end:
  12 calls a run for the two function cells, 8 for the scope cell.
- **Earlier prompts are unchanged:** 559 prompts across the earlier
  task families and cells, generated before and after the harness
  edit, are identical.
- Pilot seed 9901 for both tasks.

## 9. Pilot note (2026-12-03)

Two instances a cell on each tier, seed 9901, 88 calls a tier, no
failed call. Every transcript was read. No prompt was changed.

- **Function cut with draft and review.** The reviewers did what was
  asked: the cost specialist priced the draft's choices and said when
  it was over budget, the rules specialist named the pairs and barred
  options the draft broke, and the value specialist proposed swaps.
  The value specialist kept proposing options the client will not
  accept, because nothing in its material says they are barred.
- **The same rounds without the draft.** The specialists sent further
  material, some of it repeated. That is their choice under a neutral
  instruction and it is left as it is.
- **Scope cut with one review.** The teams confirmed or adjusted
  their own choices.
- Pilot runs are not counted in any result. Files:
  `data/pilot/h-pilot-haiku.json`, `h-pilot-sonnet.json`.

## 10. Full-run note (2026-12-03)

- 16 instances a cell on both tiers: 1,408 calls in 12 batches, no
  failed call. With the pilots, 1,584 (792 on the stronger tier). The
  run stands at about 17,670 of 18,000 and about 4,930 of 5,200 on
  the stronger tier.
- Every result was rebuilt from the recorded answers and matched line
  for line.
- **Counted after the run, not registered:** for each run, the rules
  the final result broke, how many of those had been named to the
  owner at any step and in the last round, how many were not broken
  by the last reviewed draft, and how many choices the owner changed
  after the last review. Also the owner's claim at each step, and the
  worth of valid results. The harness edit that adds the first set
  changed no prompt: 704 prompts for the measure H cells were
  identical before and after, and the 128 result lines were identical
  apart from the added counts. The per-run files with these counts
  are in `data/measureH/with-detail/`.
- **A gap in a registered measure.** The count of what a draft breaks
  (H5) covers barred pairs, dependencies and barred options. It
  leaves out the budget and, on the portfolio, the category limit.
  One draft on the stronger tier broke only the category limit; the
  review named it.
- The earlier cells used for comparison are those of measure G (the
  staged plan) and measures E and F (the portfolio), on the same
  instances, run earlier the same day.

