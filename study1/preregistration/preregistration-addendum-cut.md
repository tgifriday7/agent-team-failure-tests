Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 04:46:20 +0000; SHA-256 of the original at that commit: 19167dd2657705cfb57fc1b229b0ee152783123f5bfe6d90b8fe3bd29601351a.

Run 2026-12-03. Result: E1 held on both tiers; E2 was not supported; E3 held on the weaker tier and failed on the stronger; E4 and E6 held in part; E5 failed; E7 held in its main part. See `analysis/measureE-analysis.md`.

Set in outline on 2026-12-03: the three things varied in section 3 [edited for release]. The task details, the cells and the predictions below were written by the lead after that and before any run.

Built 2026-12-03 after the predictions were committed, as task family TF in `harness/run_workflow.js`, and checked with stand-in agents. Every earlier condition's prompts were confirmed unchanged (407 compared). The ceiling of the scope cut, computed by search on the 16 run instances, averages 93% of the best possible (87% to 97%) at both levels of crossing. Details fixed at build: the division's file lists every pair and dependency that touches one of its projects and names the other project's division; the owner is told each division's share, and on the boundary form is told the form; the owner has up to two turns, as in measure D.

One change made in the pilot, 2026-12-03, before any run that counts. In the first pilot an owner working from boundary-form reports wrote that the reports "don't state the Infrastructure staffing limit," guessed the limit was three, and submitted an invalid set. The form I had written listed what crosses a division's boundary and left out the one rule that applies to the whole portfolio, and members following the form left it out too. Members on the plain handoff had included it unprompted. That is a fault in my form, not a finding about forms. The owner in both scope-cut cells is now told the two portfolio-wide rules, the total budget and the category limit, on the reasoning that whoever divides a budget into shares knows the rules that apply to the whole. The function cut is unchanged, so that it repeats measure D. The scope-cut cells are piloted again before the full run.

The second pilot (the four scope-cut cells, two instances each, on the weaker tier, 39 calls, saved as `data/pilot/e-pilot2-haiku.json`) was read at the transcript level. The owner used the stated limit in every run. Three things were seen that the full run will count. Each division tends to fill both places in the limited category, so the three sets together break the category limit before the owner touches them in every run so far. On the plain handoff, members reported that the limit existed and not which of their projects fell under it, or named them in a note, where the project numbers are removed as they were told they would be. One owner then kept a set that broke the limit, and another kept one division's set and discarded the other two. On the boundary form the owner received the category of every limited project put forward and no set was invalid. The harness was not changed after this pilot. The three pilots used 159 calls. The full run is 16 fresh instances a cell on seed 7107.

# R9 addendum: where the cut falls, and what the handoff carries (measure E)

Written 2026-12-03, before the task was built. An addendum to
`preregistration/preregistration.md`, whose sections 3, 10 and 12 still govern, and
a follow-on to `preregistration/preregistration-addendum-capacity.md` (measure D).

## 1. Why this is the next test

Measure D limited what any party could hold and pass on, and every
arrangement lost a third or more of the result. An objection to that
design: organizations facing too much material do not only
summarize upward. They delegate the work to teams whose scope each can
hold, and spend the limited information budget on what has to cross
between them. The variation to account for: teams
arranged to hand off well, and teams that are not. [edited for release]

Measure D had no arrangement that moved the decision down to where the
material was. It cut the work by function (costs, values, rules), which
leaves no member able to decide anything alone. This test adds the
other cut.

## 2. The question

1. Under the same limits, does cutting the work by scope, with each
   team deciding its own part, keep more of the result than cutting it
   by function?
2. How fast does that advantage fall as more rules cross the cut?
3. What is a designed handoff worth, and does its worth depend on how
   much crosses?

## 3. The task and the three things varied

The measure D portfolio: 30 projects, a budget, barred projects, barred
pairs, dependencies and a limit on one category, with the best possible
result found by search. The projects fall into three divisions of ten.
The limits are the ones measure D ended with: no agent call holds more
than a third of the material, and a report carries at most 12 facts of
a fixed form.

**Where the cut falls.**

| Cut | What each team holds | Who decides |
|---|---|---|
| By function (as in measure D) | One kind of fact for all 30 projects: costs, or values, or rules | The owner, from three reports |
| By scope | Every fact about its own ten projects, the rules that touch them, and a third of the budget | Each team decides which of its own projects to put forward. The owner assembles the three sets and may drop projects |

**How much crosses the cut.**

| Level | Barred pairs | Dependencies |
|---|---|---|
| Few | All 10 inside one division | All 7 inside one division |
| Many | 7 of 10 link two divisions | 5 of 7 link two divisions |

At both levels the budget is shared (handled by the equal shares) and
the category limit applies across the whole portfolio. So "few" is not
"none": the category limit always crosses.

**What the handoff carries (scope cut only).**

| Handoff | What the team is told about its report |
|---|---|
| Plain | The whole task, the structure and the 12-fact limit. It chooses what to report |
| Boundary form | The same, and a fixed order for the report: each project put forward; every rule linking one of them to a project outside the division; which of them are in the limited category; the division's total spend; then cost and value of the projects put forward, starting with any named in a crossing rule or in the limited category |

## 4. What is run

For each level of crossing, on the same 16 instances:

| Cell | Calls a run, expected |
|---|---|
| Reference: one party holding everything, no limits | 1 |
| Function cut, members know the task | 5 |
| Scope cut, plain handoff | 4 to 5 |
| Scope cut, boundary form | 4 to 5 |

Eight cells, 16 instances, both tiers, at low effort. The instances at
the two levels share projects, costs, values and categories and differ
only in which pairs and dependencies exist. A two-instance pilot of
every cell on each tier is read at the transcript level before the run.

## 5. What is measured

Attainment, whether the set was valid, what an invalid set broke, the
owner's claim, and calls, as in measure D. Added, by code:

- **The ceiling of the scope cut.** The best valid result reachable
  when each division spends no more than its third of the budget. This
  is what the cut costs before anyone makes a mistake.
- **The sets as put forward.** Whether the three divisions' choices,
  taken together before the owner touched them, were valid, and what
  they were worth.
- For an invalid set, whether the rule broken lay inside one division
  or crossed between two.

## 6. Predictions, written before the task was built

| # | Prediction | What would count against it |
|---|---|---|
| E1 | With few crossings, the scope cut with the boundary form reaches 70% or more on both tiers and beats the function cut by 30 points or more | Under 55%, or within 15 points of the function cut |
| E2 | The scope cut falls as crossings rise: with the boundary form, 15 points or more lower at "many" than at "few" | A fall under 5 points |
| E3 | The boundary form is worth 15 points or more over the plain handoff at "many", and under 10 at "few". A designed handoff earns its place where things cross | Under 5 points at "many", or as large at "few" as at "many" |
| E4 | The function cut stays under 40% at both levels and does not move with crossings (within 10 points), because it has no divisions for a rule to cross | Over 50% at either level |
| E5 | In the scope cut, invalid sets break crossing rules or the shared category limit. Rules inside one division are broken in fewer than one invalid set in five | Rules inside a division broken in more than a third of invalid sets |
| E6 | The cut has a cost before any mistake: the ceiling of the scope cut averages between 85% and 97% of the best possible. With few crossings and the boundary form, teams come within 15 points of it | Teams more than 25 points under the ceiling at "few" |
| E7 | On the plain handoff at "many", the stronger tier beats the weaker by 15 points or more, because its members work out unprompted what has to cross. With the boundary form the tiers are within 10 | The tiers within 5 points on the plain handoff |

E3 is the one that bears most on design [edited for release]: it says when a designed
handoff is worth its cost. E2 is the one I am least sure of, because an
owner told about a crossing rule can drop a project and keep most of
the value.

## 7. Cost

About 15 calls an instance at each level: about 480 calls a tier, 960
for the run, and about 120 for the pilots. About 1,080 calls, of which
about 540 on the stronger tier. [removed: private material] The run
stands at about 12,750 of the 14,000 ceiling and about 2,550 of the
3,500 allowed on the stronger tier, so this fits inside both and leaves
about 170 calls.

## 8. Limits known in advance

- **Equal budget shares are one way to split a shared resource, and a
  crude one.** A real organization negotiates shares. The ceiling in
  section 5 measures what the crude split costs.
- **The cut is given, and it is clean by construction at "few".** The
  test does not ask how a team finds a good cut, which is most of the
  design problem in real work.
- **No party can ask another a question.** The handoff is one report,
  one way.
- **The boundary form is one design.** A finding about it is a finding
  about that form.
- Everything in section 4 of `analysis/measureD-analysis.md` and
  section 9 of `report.md` still applies: imposed limits,
  one task family, one sitting, a computable best answer, uniform
  willingness.
