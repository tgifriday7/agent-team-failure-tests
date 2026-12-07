Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 08:45:11 +0000; SHA-256 of the original at that commit: 6bd761c4d7b5dace7fe881e09c440b4073d4cec3e079be91821d1f113f49b906.

Run 2026-12-03. Result: G1, G2, G3, G5 and G7 held. G4 held on the stronger tier and came in short on the weaker (+13 against 15 predicted). G6 held on the weaker tier and came in short on the stronger, and the reason given for it was wrong. See `analysis/measureG-analysis.md`.

Set in outline on 2026-12-03 [edited for release]: repeat the cut by scope against the cut by function, with the complete report form, on a second and different task, the staged plan enlarged so that no party can hold it, in four arrangements on both models, for about 650 calls. The task details, the form and the predictions below were written by the lead after that and before the task was built.

# R9 addendum: the cut, on a second task (measure G)

Written 2026-12-03, before the task was built. An addendum to
`preregistration/preregistration.md`, whose sections 3 and 12 still govern, and a
follow-on to `preregistration/preregistration-addendum-cut.md` (measure E) and
`preregistration/preregistration-addendum-repairs.md` (measure F).

## 1. Why this is the next test

Everything R9 says about material too large to hold rests on one task,
the portfolio: that a cut by scope keeps far more than a cut by
function, that a report form has to carry what crosses a part's
boundary and what holds the part together, and that the form is worth
most to the weaker model. A finding on one task may be a fact about
that task. The proposed design guide gives this as advice, so it needs
a second task before the "one task" label can come off, or before the
advice is narrowed.

The second task is chosen to differ from the first in the ways most
likely to matter:

| | Portfolio (measures D to F) | Staged plan (this test) |
|---|---|---|
| The choice | Any subset of 30 projects | Exactly one option at each of 12 stages |
| What the owner can do to fit the parts together | Drop a project | Replace an option with another. It cannot leave a stage empty |
| Value | Adds up across projects | Adds up, plus bonuses that depend on which two options are chosen together, some of them in different parts |
| Rules | Barred projects, barred pairs, dependencies, one category limit | Options the client will not accept, and pairs of options that cannot be combined |

In the portfolio an owner told of a clash could drop one project and
keep the rest. Here it has to find a replacement it knows nothing
about, and one part's best choice depends on its neighbor's.

## 2. The question

1. Under the same limits, does the cut by scope keep more of the result
   than the cut by function on this task too, and by how much?
2. Does a report form built on the same three rules (what crosses, what
   holds the part together, what can void a result first) help here,
   and for which model?
3. What does the cut cost on a task where the owner cannot simply drop?

## 3. The task

A delivery plan: 12 stages in order, four options at each stage, 48
options. Each option has a cost and a value. The plan must stay within
a budget, use no option the client will not accept, and combine no two
options that cannot be combined. Some pairs of options carry a bonus
when both are chosen. Rules and bonuses link options in stages that are
next to each other, and in some cases two apart, as in the plan task
of the earlier rounds. A plan that breaks a rule is worth nothing. The
best possible plan is found by search.

The stages fall into three phases of four. A rule or a bonus crosses
the cut when it links options in two phases, which happens only around
the two phase boundaries.

The limits are those of measures D to F: no agent call holds more than
a third of the material, and a report carries at most 12 facts of a
fixed form.

The material is in six memos for the cut by function: costs in two,
values and bonuses in two, the "cannot be combined" list in one, and
the options the client will not accept, with the rest of that list, in
one.

Set at build, and recorded: how often a pair of options cannot be
combined and how often it carries a bonus, so that (a) the three
phases' own best plans, put together by code, are valid together in
roughly 40% to 65% of instances, and (b) the best plan reachable with
each phase held to a third of the budget is 85% to 97% of the best
possible. Both are computed by search and involve no agent.

## 4. What is run

On the same 16 instances, on both tiers at low effort:

| Cell | What it is | Calls a run, expected |
|---|---|---|
| Reference | One party holding all six memos, no limits | 1 |
| Cut by function | Three members hold costs, values and bonuses, or rules, for all 12 stages, and know the whole task. Each reports within 12 facts to an owner who holds nothing and decides | 5 |
| Cut by scope, plain report | Three phase teams each hold every fact about their own four stages and a third of the budget, and each chooses its four options. Each reports within 12 facts, choosing what to report. The owner is told the rules that apply to the whole plan, assembles the plan and may replace an option | 4 to 5 |
| Cut by scope, complete form | The same, with a fixed order for the report | 4 to 5 |

The complete form, in order:

1. the option chosen at each of the team's stages;
2. every "cannot be combined" rule that links a chosen option to an
   option in another phase;
3. for each chosen option named in (2), one replacement at the same
   stage that is valid with the team's other choices and keeps the
   team within its share: the one in the fewest "cannot be combined"
   rules with another phase, followed by each such rule it is in. If
   no other option at that stage qualifies, a statement that none
   exists (amended at build, before any agent call; see the build
   note);
4. every bonus between two of the team's own chosen options;
5. every bonus that links a chosen option to an option in another
   phase;
6. the team's total spend;
7. with the items left, cost and value of the chosen options.

Items 1, 2 and 5 are what crosses. Items 3 and 4 are what holds the
part together: a replacement the owner can use without breaking the
part, and the bonuses it gives up by using one. Item 2 comes before
anything that only improves the result. This is the fourth form I have
written in this series, and the first three each had a fault.

A two-instance pilot of every cell on each tier is read at the
transcript level before the run.

## 5. What is measured

Attainment, whether the plan was valid, what an invalid plan broke
(inside a phase or across two), the owner's claim, and calls, as
before. Added, by code:

- the ceiling of the scope cut: the best plan with each phase held to
  a third of the budget;
- the three phases' choices as put forward: valid together or not, and
  their value;
- how many options the owner replaced, and how many of those
  replacements had been offered by the team;
- the share of crossing "cannot be combined" rules touching a chosen
  option that reached the owner;
- under the cut by function, the share of all rules that reached the
  owner.

## 6. Predictions, written before the task was built

| # | Prediction | What would count against it |
|---|---|---|
| G1 | The cut by scope with the complete form beats the cut by function by 30 points or more on both tiers | Within 15 points on either tier |
| G2 | The cut by function stays under 40% on both tiers, and most of its invalid plans combine two options the owner was never told could not be combined | Over 55% on either tier |
| G3 | The cut by scope on the plain report beats the cut by function by 20 points or more on both tiers | Within 10 points on either tier |
| G4 | The complete form is worth 15 points or more over the plain report on the weaker tier, and is within 10 points of it on the stronger | Under 5 points on the weaker tier, or 15 or more on the stronger |
| G5 | Under the cut by scope, no team puts forward choices that break a rule inside its own phase (at most 2 of 96 team reports a tier), and on the complete form no final plan breaks a rule inside a phase in more than 1 of 16 runs a tier | 4 or more final plans on the form on either tier break a rule inside a phase |
| G6 | The cut costs more here than in the portfolio. With the complete form, both tiers finish 10 points or more under the ceiling of the scope cut, because teams choosing blind miss bonuses across the boundary and the owner has to replace where it could drop before | Within 5 points of the ceiling on both tiers |
| G7 | The reference reaches 80% or more on both tiers, and the cut by scope with the complete form is within 20 points of it on the stronger tier | The reference under 60% on either tier. Then the task is too hard for one party and the comparison says little |

G1 and G3 are the replication. G4 and G5 ask whether the three rules
for a report carry over. G6 is the one I am least sure of: a larger
cost would narrow the advice, and I may have the direction right and
the size wrong.

If G1 or G3 fails, the design guide's step on cutting the work goes
back to "one task" and says so. If they hold, the label changes to two
tasks, both built by the same person on the same harness.

## 7. Cost

About 15 calls an instance: about 240 a tier, 480 for the run, and
about 170 for pilots and one repeat pilot. About 650 calls, of which
about 320 on the stronger tier. The run stands at about 15,580 of the
16,500 ceiling and about 3,890 of 4,800 on the stronger tier, so this
fits inside both and leaves about 270 calls. The ceiling is still the
lead's figure.

## 8. Limits known in advance

- **Both tasks are mine.** A second task built by the same person on
  the same harness is weaker than an independent one. It rules out
  "only the portfolio" and no more.
- **The cut is given, and the plan has a natural one.** Rules and
  bonuses link nearby stages only, so cutting by phase leaves little
  crossing. A plan whose rules link distant stages has no such cut.
- **One level of crossing.** Measure E varied it. This test does not.
- **The form is one design,** and its item 3 asks a team for more work
  than any earlier form did.
- Everything in section 8 of the measure E addendum and section 9 of
  `report.md` still applies: imposed limits, one sitting,
  a computable best answer, uniform willingness, 16 instances a cell.

## 9. Build note (2026-12-03, before any agent call)

**Parameters.** A pair of options in linked stages cannot be combined
with probability 0.15 and otherwise carries a bonus of 5 to 16 with
probability 0.16. Stages two apart are linked with probability 0.4. At
each stage the highest-value option is one the client will not accept
with probability 0.3. The budget is 90% to 100% of the sum of each
stage's median cost. Run seed 7207, pilot seed 9901.

**Against the two targets,** on the 16 run instances, by search:

- the three phases' own best plans are valid together in 10 of 16
  (63%; target 40% to 65%). On the pilot seed, 7 of 16. Every failure
  is a pair that cannot be combined across two phases;
- the best plan with each phase held to a third of the budget
  averages 93% of the best possible, from 85% to 98% (target 85% to
  97%).

An instance has on average 37 pairs that cannot be combined, 39
bonuses and 3.6 options the client will not accept. Of these, 8.5
pairs and 9.2 bonuses cross a phase boundary.

**The form was amended before it met a model.** Item 3 as written
with the predictions asked for a replacement in no crossing rule at
all. Counted by code on the run instances, with each phase choosing
its own best plan, 50 chosen options were named in a crossing rule
and only 17 had such a replacement, so the line would have read "none
exists" two times in three. The amended item 3 asks for the
replacement with the fewest crossing rules and those rules. 30 of the
50 have one. The other 20 have no replacement at their stage that
keeps the phase valid and within its share. That is the task: a clash
there takes two changes to fix, and no form of this kind carries
that. The predictions were not changed.

**Room in the report.** With each phase choosing its own best plan,
items 1 to 3 fit in 12 facts in 47 of 48 reports and items 1 to 6 in
33 of 48. The middle phase, which has two boundaries, needs more than
12 for items 1 to 6 in 10 of 16. What is cut first is bonuses and
spend, which improve a plan and cannot void one.

**A stand-in that follows the form** (code in place of agents, the
owner using an offered replacement where two chosen options clash)
reaches a valid plan in 13 of 16 with the form and 10 of 16 without,
at 75% and 58% of the best. That is a check that the measures work,
and a rough guide to what the form can carry on these instances.

**A fault in the search was found and fixed at build:** it did not
check the budget when it placed the last option. No instance from the
faulty search was used.

**Earlier prompts are unchanged:** 579 prompts across the earlier
task families, generated before and after the harness edit, are
identical.

## 10. Pilot note (2026-12-03, before the full run)

Two instances a cell on each tier, on the pilot seed, 55 calls, read at
the transcript level. One of the two instances has a clash between
the phases' choices and one does not. No prompt was changed.

- Every cell did what its prompt asked, and the scores match the
  transcripts.
- On the form, teams on both tiers filled the report in the order
  given: choices, the crossing rules that touch them, a replacement
  with its own crossing rules or "none exists", bonuses, spend. On the
  instance with a clash both owners used the replacement a team had
  offered and reached the scope cut's ceiling.
- On the plain report, teams on both tiers reported the clash, since
  each sees the rule in its own file, and some offered replacements
  unasked, for options that were in no clash. The stronger tier's
  owner replaced an option with one nobody had described and broke a
  rule inside that phase. The weaker tier's owner made the same swap
  on its first turn, called it a placeholder, and on its second turn
  swapped the other side to an option no rule it held touched. That
  plan was valid.
- Under the cut by function all four plans were invalid. Each owner
  held 36 facts about 48 options and about a quarter of the rules.
- The reference reached 84% to 100% in one call.

The plain report here already carries more than the plain report did
in the portfolio, because a team sees every crossing rule that touches
its own options. That bears on G4 and is noted before the run.

