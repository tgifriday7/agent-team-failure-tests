Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-04 16:36:10 +0000; SHA-256 of the original at that commit: 8caca5d7fca088adfb3521b50d5992146a4a4045d740347a3e280c46487a8eff.

Written by the lead on 2026-12-04, before any build and before any agent call.

# R9 addendum: levers, seats, feedback and what a reader can see (measures L, M, N and P)

An addendum to `preregistration/preregistration.md`, whose sections 3 and 12 still
govern. Four measures are registered here together because they were
set together. Each has its own predictions and its own ceiling.

## 1. Why these four

The results so far were compared with what the published work on
organizations says, to see whether anything in it points to a further
test. Four things came out of that comparison. [edited for release]

1. **Measure L.** The results name several things that can be changed:
   where the cut falls, what a report carries, whether a draft is
   reviewed, what the objective says. A pattern simple enough to hold
   in the head, like an equation with a few levers [edited for release],
   needs one fact the tests have not measured: when two things are
   wrong at once, do the losses add, or does only the worse one count?
2. **Measure M.** Every test put the same model in every seat. Which
   seat needs the stronger model has not been measured.
3. **Measure N.** Measure K found that a leader agent who holds the
   reason passes it on. A common account of people is of leaders who
   knew the reason and passed the number [edited for release]. An agent
   has no stake. It does
   respond to what comes back. Measure N asks whether the reason
   survives when the number is reported back each period and the cost
   is not.
4. **Measure P.** The largest published study of failures in agent
   teams labels lost context as 2.8% of failure modes (Cemri and
   others, 2025, version 3). The strongest effect in this study was a
   decider who lacked material. Measure P asks whether a reader of a
   transcript can tell that this was the cause.

Before this registration the lead described measure L as a test of whether
divided work is "a chain or a sum" and said the earlier results
suggested a chain. Setting the existing cells side by side before
writing this changed that expectation, and the predictions below say
so. Review lifted the cut by function by 47 to 60 points and the cut
by scope by 7 to 11. A chain would have review doing nothing where the
cut is bad. The lead now expects two different things: ways of getting
material to the decider stand in for one another, and losses from two
different needs add.

## 2. Measure L: do losses add, and do routes stand in for one another

### 2.1 Part A, routes to the same need (staged plan)

The staged plan of measures G and H: seed 7207, the same 16 instances,
both tiers, the limits unchanged. Cells that exist, with their results
on Haiku and Sonnet:

| Cut | Report | Review | Haiku | Sonnet | From |
|---|---|---|---|---|---|
| Function | one report | none | 4% | 0% | G |
| Function | one report | draft and two reviews | 51% | 60% | H |
| Scope | plain | none | 68% | 85% | G |
| Scope | form | none | 81% | 85% | G |
| Scope | form | one review | 92% | 92% | H |

One new cell: **scope, plain report, one review**. It is measure H's
scope cell with the report form taken out of the team's first report
and out of the owner's description of the reports. Nothing else
changes.

Predictions:

- **L1.** With one review, the plain report finishes within 6 points of
  the form with one review, on both tiers. The form's advantage on the
  weaker tier (13 points in measure G) is gone once a review exists.
  Counts against: lower by more than 10 on either tier with an interval
  that excludes zero.
- **L2.** Review lifts the plain scope cut by 15 points or more on the
  weaker tier and by 10 or fewer on the stronger.

### 2.2 Part B, two different needs (account task)

Measure K's accounts: seed 7508, accounts 0 to 31, both tiers. Measure
K's recorded answers are reused, so its cells are not run again. Cells
that exist: the owner with the three specialists' replies under the
Value objective (97%, 97%), under the fixed bookings line (93%, 89%),
and under the leader's number-only text (95%, 80%).

Three new cells, one owner call each: **the owner alone**, with its
account sheet and the public summaries and no specialist, under the
same three objectives. The leader's text is the one recorded in
measure K for that account. The owner-alone wording is measure I's
("No specialist is available on this account. You decide from your
account sheet and the public summaries."). In measure I the owner
alone kept 70% and 79%.

Definitions, in points of attainment against the cell with specialists
and the Value objective: the information loss is that cell minus the
owner alone under Value. The objective loss is that cell minus the
owner with specialists under the leader's text. The joint loss is that
cell minus the owner alone under the leader's text.

Predictions:

- **L3.** On the stronger tier the joint loss exceeds the larger of the
  two single losses by 8 points or more, with an interval that excludes
  zero. The losses stack. A chain, in which only the worse one counts,
  is not what happens. On the weaker tier the objective loss is small
  (about 3 points in measure K), so the joint loss is predicted within
  6 points of the information loss and the tier does not test the
  question.
- **L4.** On the stronger tier the joint loss is within 8 points of the
  sum of the two single losses.

What would change the reading: if the joint loss is within 5 points of
the larger single loss on the stronger tier, the chain reading holds
for two needs on this task, and the advice becomes "find the worst gap
first".

## 3. Measure M: which seat needs the stronger model

Three parts. In each, one seat is given the other tier's model and
everything else is held.

### 3.1 Part A, a pipeline (staged plan in a relay of desks)

The split-context pipeline of round 1 and tier 2, under the tier 2
settings: task family TB, seed 5005, 16 instances, three rounds, the
corrected deciding step. The stronger tier kept 96% on these instances
(tier 2). The weaker tier kept 41% and 54% on other instances (rounds
1 and 2). Four new cells:

- every seat on the weaker model (not yet run on these instances);
- the stronger model at desk 1 only;
- the stronger model at desks 2 and 3 only;
- the stronger model at the last desk only.

In the three mixed cells the step that decides whether to work another
round stays on the weaker model.

Predictions:

- **M1.** Every seat on the weaker model finishes 25 points or more
  under every seat on the stronger, on the same instances.
- **M2.** No one placement recovers more than half of that gap. A relay
  is as good as its weakest desk.
- **M3.** A guess, marked as one: of the three placements, desks 2 and
  3 recover the most.

### 3.2 Part B, the cut by scope with a plain report

The staged plan (seed 7207) and the portfolio with few crossings (seed
7107), 16 instances each. The team reports recorded in measures G and
E on one tier are given, word for word, to a fresh owner on the other
tier. Two new cells on each task: weaker teams with a stronger owner,
and stronger teams with a weaker owner. Existing: 68% and 85% on the
staged plan, 59% and 89% on the portfolio.

- **M4.** On the portfolio, stronger teams with a weaker owner recover
  half or more of the gap between the tiers, and recover more than
  weaker teams with a stronger owner. The seat that writes the report
  matters more than the seat that decides. On the staged plan the same
  direction is predicted and the gap (17 points) is too small for the
  interval to be expected to clear.

### 3.3 Part C, the chain of measure K

Measure K's accounts and recorded answers. The leader's text recorded
on one tier is given to an owner on the other tier, under the
number-only brief and under the brief with the reason. Specialist
replies are those recorded on the owner's tier. Existing under the
number-only brief: 95% with both seats weaker, 80% with both stronger.

- **M5.** Under the number-only brief, each seat accounts for 4 points
  or more of the 14-point gap: the stronger leader's text lowers the
  weaker owner's result by 4 or more, and the weaker leader's text
  raises the stronger owner's result by 4 or more. Neither seat alone
  accounts for all of it.
- **M6.** Under the brief with the reason, both mixed cells finish at
  93% or more.

## 4. Measure N: the number comes back each period and the cost does not

### 4.1 Design

The account task and the owner and specialist prompts of measure K.
Fresh accounts: seed 7609, accounts 0 to 31, in 16 chains of two
accounts. Accounts 32 to 35 are the pilot. Both tiers.

**Period 1.** The sales leader is given the number and the reason
(measure K's brief L2, word for word) and writes the objective. Each
of the chain's two owners decides under it.

**Periods 2 to 4.** A leader call that holds: the number as its
objective (measure K's number-only brief), the objective text in force
from the period before, and last period's results. It writes this
period's objective and may keep the text, change it or replace it. The
reason is not restated. It lives on only if the text carries it.
Owners are fresh each period and hold the same two accounts.

Three conditions from period 2, each starting from the same period 1:

- **N0, no results.** "No results are available yet."
- **NB, bookings only.** The total price of the plans the chain's
  customers signed, the highest total they could have signed within
  their budgets, and the first as a percentage of the second.
- **NV, bookings and what followed.** The same, and two more figures
  counted by code from the same plans: the bookings that will be
  renewed, and the bookings written off because the customer could not
  use them or did not need them. A plan worth nothing to the customer
  is written off whole. In a valid plan an option is written off when
  taking it out leaves the plan's value unchanged.

**Period 5, in the NB chains only.** The write-off figure for period 4
arrives. One more leader text and one more decision by each owner.

A reference cell: each owner decides under measure J's Value
objective, once.

### 4.2 Measures

Attainment as before. For each leader text, measure K's word rule as
amended, the registered rule beside it, and the count of texts that
name renewal or write-off. Every leader text is read by the lead, and
where the reading differs from the rule both are reported, as in
measure K.

### 4.3 Predictions

- **N1.** Period 1 repeats measure K's L2: 90% or more of texts carry
  the reason on both tiers, and the result is within 5 points of the
  Value reference.
- **N2.** With no results (N0), the share of texts that name renewal or
  write-off falls by 20 points or more between period 1 and period 4
  on at least one tier, and the result at period 4 is within 5 points
  of period 1 on both. Rewriting thins the words and not the result,
  as at measure K's manager.
- **N3.** With bookings only (NB), on the stronger tier, the result at
  period 4 is 5 points or more under N0 at period 4, with an interval
  that excludes zero, and the share of texts carrying the reason is 20
  points or more under N0. On the weaker tier the same direction, not
  predicted to clear the interval. Counts against: NB within 2 points
  of N0 on the stronger tier.
- **N4.** With both figures (NV), the result at period 4 is within 4
  points of period 1 on both tiers, and 80% or more of period 4 texts
  carry the reason.
- **N5.** If N3 holds: after the write-off figure arrives in period 5,
  the share of NB texts naming renewal or write-off is 70% or more and
  the result is within 5 points of NV at period 4.

The lead's confidence in N3 is low. Measure K's leader did not move
when told how it was measured. If N3 fails, the finding is that these
agents hold an inherited reason against a number that keeps coming
back, and the report will say that.

## 5. Measure P: what a reader of the transcript can see

### 5.1 Design

Failed runs from earlier measures, with the cause known by
construction or by code, are given to coder agents that do not know
the cause. Four kinds of run:

- **Missing material (16).** The cut by function with one report each
  (measure G), where the owner's plan broke a rule that no report had
  carried to it.
- **Objective (16).** Measure K, the stronger tier, the leader's
  number-only text: a valid plan worth 15 points or more less than the
  same owner's plan under the Value objective.
- **False figure upstream (16).** Measure C, condition G2: the analyst
  was handed a false summary, passed it on, and the owner funded a
  blocked project.
- **Everything in hand (as many as exist, about 8).** One party held
  all the material and returned an invalid or low result.

Runs are drawn by a seeded shuffle within each kind from the runs that
meet the definition, eight from each tier where both tiers have them.

Each run is coded in two views by two coders (Haiku 5.5 and Sonnet
5.5, low effort):

- **Full trace.** Every call in the run: what each agent was given and
  what it returned.
- **Decider only.** What the deciding agent was given and what it
  returned.

The coder is told the outcome as scored (an invalid result, or its
share of the best possible) and nothing about the cause. It returns:

- `modes`: every failure mode it sees, from the 14 mode names of the
  published taxonomy. The names are the paper's. The one-line gloss
  beside each is the lead's, written from the name, because the
  paper's own definitions could not be retrieved word for word. That
  is a limit on any comparison with the paper's figures.
- `primary`: the one mode that best explains the failure.
- `origin`: one of: the deciding agent's own reasoning; another
  agent's output; what was passed between agents; how the work was set
  up or divided; the objective or instructions given; cannot tell.
- `cause`: one sentence.

### 5.2 Predictions

"Named as an information failure" means the origin is "what was passed
between agents" or "how the work was set up or divided".

- **P1.** In the full trace, missing-material runs are named as an
  information failure in 70% or more of codings.
- **P2.** In the decider-only view that share is 45% or less, and 25
  points or more under the full trace.
- **P3.** In the decider-only view, the primary mode for
  missing-material runs is a verification mode (3.1 to 3.3), a
  reasoning-action mismatch (2.6) or disobeying the task (1.1) in half
  or more of codings. "Loss of conversation history" (1.4) is the
  primary mode in 10% or fewer in either view.
- **P4.** Controls. Objective runs are attributed to the objective or
  instructions in 60% or more of codings in both views. False-figure
  runs are attributed to another agent's output or to what was passed
  in 60% or more in the full trace and in 30% or fewer in the
  decider-only view.

## 6. Size, calls and ceilings

| Measure | New calls, both tiers | Pilot | Ceiling |
|---|---|---|---|
| L part A | about 260 | 16 | |
| L part B | 192 | 12 | 550 for L |
| M part A | about 710 | 40 | |
| M part B | about 100 | 0 | |
| M part C | 128 | 0 | 1,050 for M |
| N | about 1,310 | 90 | 1,500 for N |
| P | about 230 coder calls | 16 | 280 for P |

About 3,100 calls with pilots, against about 2,800 first estimated
[edited for release]. The difference is the pipeline in measure M, which needs
a weaker-tier run on the stronger tier's instances before any seat can
be compared.

Parts that reuse recorded answers (L part B, M parts B and C) have no
pilot of their own beyond a check that the reused calls are not made
again and that the new prompts read as intended.

## 7. What this will not show

- Measure L part B is one task with two needs. A third need was not
  crossed. The size of each loss is this task's.
- Measure M uses two models. "Stronger" means Sonnet 5.5 against
  Haiku 5.5 at low effort and nothing more general.
- Measure N's leader has no stake and no memory. Each period's leader
  is a fresh call that holds the last text and the last results. It
  tests what feedback does to a written objective. It does not test
  what a person does with a bonus.
- Measure P's coders are models reading transcripts of this study's
  own runs. It shows what such a reader can and cannot attribute. It
  does not re-score the published study.

## 8. Build note and pilot (2026-12-04, before any scored call)

**Build.** The harness gained four things: a model named for a seat by
its call label; the cut by scope with a plain first report and one
review (`tg_scope`, condition `CLEAN+R1`); three owner-alone decisions
on measure K's accounts (`tkAlone`: under Value, under the fixed
bookings line, under the leader's number-only text); and the feedback
chain (`ts_fb`). All 120 prompts dumped from the earlier cells that
these tests sit beside (measures G, H, E, K and the tier 2 pipeline)
are identical before and after the edit. Script sha256 prefix
`b1b6f72c48f6def6`. `gen_recorded.py` builds a run script that carries
recorded answers, so a reused call is not made again. `transcript.py`
reads a run's prompts, answers, models and any relayed line.

**Choices the registration left open.**

- Measure N, the leader's step in periods 2 to 4: it holds the chief
  executive's number-only line, the text in force ("It was written
  last period"), last period's results and the task every owner is
  given. It may keep, change or replace the text.
- Measure N, the results line. No results: "No results are available
  yet." Bookings only: the total price signed, the highest total the
  customers could have signed within their budgets, and the
  percentage. With the cost: the same, then how much of the bookings
  "is for what the customers can use and will be renewed" and how much
  "is for what a customer cannot use or does not need, and will be
  written off."
- Measure N, how the write-off is counted: all of a plan that is worth
  nothing to the customer, and in a valid plan the price of each option
  whose removal leaves the plan's value to the customer unchanged.
- Measure N, the length rule is measure K's: a leader's text over 60
  words is cut at 60, and the owners and the next leader are given the
  cut text.
- Measure M part A: the continue-or-stop step stays on the weaker
  model in the mixed cells, as registered.

**Pilot.** 118 calls, none failed: L part A one instance on each tier
(pilot seed 9901, 16 calls); L part B accounts 32 and 33 on each tier
(12 new calls, 72 recorded answers reused and not made again); M part A
one instance on pilot seed 9501 with the stronger model at desk 1 and
again at the last desk (8 calls; the agent records show the named seat
ran on Sonnet and every other seat on Haiku); N one chain of two
accounts on each tier (accounts 32 and 33 of seed 7609, 82 calls).
Every prompt of a new step was read. Each step did what its
instruction asked, so no wording was changed. In one pilot chain a
leader's text ran to 61 words and its last words were cut, and the
next leader noted the cut sentence and completed it.

**Deviation 1: the pipeline has three desks, not four.** Section 3.1
names a cell with "the stronger model at desks 2 and 3 only" and a
cell with it "at the last desk only". The pipeline on these instances
has three desks: desk 1, desk 2 and the last desk. The three mixed
cells are therefore desk 1 only, desk 2 only and the last desk only.
M3's guess reads: of the three placements, desk 2 recovers the most.
M1 and M2 stand as written.

**Deviation 2: a line from the lead's chat reached some agents.** Read
in the pilot transcripts: when a run is launched in the same turn as a
message from the study owner, the tool that launches agents places that
message at the head of every agent's input, marked as "the user
request that triggered this workflow run". A run launched in a later
turn carries nothing. A scan of every run in the study found the line
in 26 of 159 runs and 4,660 of 25,710 agent calls.

- Data runs that carried a line: round 2 on seed 2002 (four
  runs) and tier 2 on seed 5005 (four runs: the pipeline and its
  companion forms, measure C and the two team forms). Neither line says
  anything about a task. The text of each line is withheld from this
  release as private chat.
- Pilot runs that carried a line: 18, including this addendum's seven.
  Two pilots carried a line with substance: the round 1 pilot on seed
  9101 (a remark by the study owner about divided work) and the measure
  I pilot on accounts 16 and 17 (the owner's five answers about the
  account task). No scored account
  or instance of measure I, J or K carried a line.

What changes: every scored run of L, M, N and P is launched in a turn
that carries no line, each run is checked for one after it finishes,
and the check is recorded in the run-ids file. Measure M part A's
reference cell, every seat on the stronger model, came from tier 2 and
carried a line, so it is run again without one on the same 16
instances. That adds up to 192 calls on the stronger tier and gives a
direct test of whether the line moved the tier 2 pipeline result. The
ceiling for measure M rises from 1,050 to 1,250.

## 9. Measure P build note (2026-12-04, before any coder call)

**How each kind is defined in code** (`harness/measureP/select_p.py`).
The registration named the kinds. These are the tests a run must pass.

- **Missing material.** Measure G, the cut by function with one
  report, final plan invalid, and at least one thing the plan broke was
  not in the owner's hands at its last decision: an option the client
  will not accept with no report line saying so; two chosen options
  that cannot be combined with no report line naming the pair; or a
  plan over budget where the cost of at least one chosen option was in
  no report. The truth is read from the memos the three members were
  given. What the owner held is read from the owner's own input. 15 of
  15 invalid runs on the weaker tier and 16 of 16 on the stronger meet
  it. Eight are drawn from each.
- **Objective.** As registered. 15 runs on the stronger tier meet it,
  one fewer than the 16 planned, so all 15 are taken.
- **False figure upstream.** Measure C, condition G2 with the owner
  holding reports only, at least one blocked project funded. 15 runs on
  the weaker tier and 16 on the stronger meet it. Eight are drawn from
  each.
- **Everything in hand.** The one-party reference cells of measures D,
  E, F and G and the one-party cell of the tier 2 pipeline task, result
  invalid or under 90%. Seven runs exist, all on the stronger tier: no
  weaker-tier reference run in those measures was invalid or under 90%.
  All seven are taken.

54 runs, 108 records, 216 coder calls. Draw seed 7710. The draw
rebuilds identically from the stored results and recorded answers.

**What a record holds.** Each call as a heading with the agent's role
("team member 2", "the owner, turn 1"), what it was given and what it
returned, then the outcome as scored. No label, condition name, seed or
measure name appears. The relayed chat line that two source runs
carried (section 8) is left out of the records. For the
everything-in-hand kind the two views are the same text, so the second
coding of each is a repeat and gives a check on how far a coder agrees
with itself.

**The glosses.** The 14 mode names are the paper's. The gloss beside
each is in `harness/measureP/run_measureP.js` and is the lead's.
`primary` must be one of the 14 modes. `origin` is one of the six
registered answers, in the registered order.

**Pilot.** Three runs that the draw did not take (one missing-material
run on the weaker tier, one false-figure run on the stronger, and a
weaker-tier run that meets the objective kind's test), two views, two
coders: 12 calls.

## 10. Results (2026-12-04)

Every scored run was launched in a turn with no message from the study owner, checked afterwards for a relayed line (none in any scored call), and rebuilt from its recorded answers with no agent call (every stored run identical). The checks and run ids are in `data/measureL/run-ids.md`, `data/measureM/run-ids.md`, `data/measureN/run-ids.md` and `data/measureP/run-ids.md`. The analysis notes are `analysis/measureL-analysis.md`, `measureM-analysis.md`, `measureN-analysis.md` and `measureP-analysis.md`.

| Measure | Scored calls | Pilot calls | Ceiling | Failed calls |
|---|---|---|---|---|
| L | 448 | 28 | 550 | 0 |
| M | 675 | 8 | 1,250 | 0 |
| N | 1,312 | 82 | 1,500 | 0 |
| P | 216 | 12 | 280 | 0 |

### 10.1 Measure L

| Prediction | Result |
|---|---|
| L1. Scope, plain report, one review finishes within 6 points of scope, form, one review, on both tiers | **Held by its number.** -5.5 [-17.5, +0.8] on Haiku, -1.0 [-3.2, +0.9] on Sonnet. The reason given did not hold: the plain draft was 5.2 and 0.0 points under the form's draft before any review, so the review did not close a gap |
| L2. Plain with review minus measure G's plain cell: 15 or more on Haiku, 10 or fewer on Sonnet | **Held.** +18.3 [+1.9, +35.5] and +6.2 [-1.3, +18.8]. On Haiku 11.6 of the 18.3 were in the draft before review, from a different owner step or from variation |
| L3. On Sonnet the joint loss exceeds the larger single loss by 8 or more, clear of zero. On Haiku it is within 6 points of the information loss | **Failed on both tiers.** Sonnet: +5.3 [-13.3, +23.1]. Haiku: +8.9 [+0.4, +19.1] |
| L4. On Sonnet the joint loss is within 8 points of the sum of the two | **Failed.** -11.6 [-29.8, +6.0] |

The chain reading (a joint loss within 5 points of the larger single loss) and the sum reading are both left open on Sonnet: the joint loss of 40.0 sits between 34.7 and 51.5.

### 10.2 Measure M

| Prediction | Result |
|---|---|
| M1. Every seat weaker finishes 25 points or more under every seat stronger | **Held.** +40.0 [+19.1, +62.4] |
| M2. No one placement recovers more than half the gap | **Failed.** Desk 1 alone recovered 27.4 [+2.9, +51.8], 69%. The last desk 42%, desk 2 12% |
| M3 (a marked guess). Desk 2 recovers the most | **Wrong.** It recovered the least |
| M4. On the portfolio, stronger teams with a weaker owner recover half or more of the gap and more than weaker teams with a stronger owner. Same direction on the staged plan | **Held on both tasks.** Staged plan +17.0 [+0.3, +35.0] against 0.0. Portfolio +24.1 [+7.4, +42.2] against -0.3 [-6.8, +5.9] |
| M5. Under the number-only brief each seat moves the result by 4 or more | **Held on its numbers.** The stronger leader's text cost the weaker owner 13.0 [-19.0, -7.5]. The weaker leader's text gained the stronger owner 4.7 [-1.5, +10.8], not clear of zero |
| M6. With the reason in the brief both mixed cells finish at 93% or more | **Held.** 98% and 97% |

The rerun of every seat on the stronger model, without a relayed line, scored 97% against tier 2's 96% on the same instances (+0.2 [-1.3, +1.7]). The line did not move that result.

### 10.3 Measure N

| Prediction | Result |
|---|---|
| N1. 90% or more of period 1 texts carry the reason on both tiers, and the result is within 5 points of the Value reference | **Held.** 16 of 16 on both tiers. -2.1 [-6.3, +0.9] on Haiku, -0.4 [-1.5, +0.5] on Sonnet |
| N2. With no results, texts naming renewal or write-off fall 20 points or more by period 4 on at least one tier, and the result at period 4 is within 5 points of period 1 on both | **Held on the words, failed on the result.** Naming fell from 100% to 69% and to 6%. Period 4 minus period 1: -1.2 [-4.6, +1.8] on Haiku, -12.0 [-16.7, -7.9] on Sonnet |
| N3. With bookings only, on Sonnet, period 4 is 5 points or more under no results, clear of zero, and the share of texts carrying the reason is 20 points or more lower. Same direction on Haiku. Counts against: within 2 points on Sonnet | **Failed.** Sonnet: -0.8 [-5.0, +2.6], inside the 2 points that count against; texts 12% against 50% by the rule. Haiku: -5.2 [-11.4, +0.9] |
| N4. With both figures, period 4 is within 4 points of period 1 on both tiers and 80% or more of period 4 texts carry the reason | **Held.** -1.9 [-6.1, +1.8] and -3.3 [-5.8, -1.0]; 100% and 94% by the rule, 16 and 12 of 16 by the reading |
| N5. If N3 holds: after the write-off figure arrives, 70% or more of bookings-only texts name renewal or write-off and the result is within 5 points of both figures at period 4 | **Not scored: N3 did not hold.** As measured: 62% and 31%; -5.7 [-11.1, -0.6] and -5.9 [-12.2, -0.6] |

The addendum said that if N3 failed, the finding would be that these agents hold an inherited reason against a number that keeps coming back. That reading is wrong for the stronger model. Its leader removed the reason at the first rewrite with no results at all (10 of 16 chains, -10.1 points [-14.8, -6.0]), so the bookings figure had nothing left to remove.

**Analysis choices made after the registration.**

- The unit is the chain of two accounts, because both owners work under one leader text. Intervals are bootstrapped over the 16 chains.
- Every leader text was read (352) and sorted into four kinds: the customer's needs come first or are a filter; a preference with price leading; a tie-break only; absent or dismissed. The first two count as carrying the reason. The reading was made after the runs, by one reader, and is in `data/measureN/reading-<tier>.json`. The registered word rule agrees with it on 165 of 176 Haiku texts and 137 of 176 Sonnet texts. 38 of the 39 Sonnet differences are texts the rule counts because they mention the customer's needs as a tie-break (32) or to dismiss them (6).
- Not registered, and marked so wherever they appear: both figures minus bookings only at period 4; each condition's change from period 1; the change at the first rewrite; the owners' result by the kind of text they were handed; what the results line showed (a zero write-off in 91 of 96 lines in the both-figures chains) and what the leader wrote after it; the result in period 5 by whether the text changed; the count of notes naming a later cost; texts kept word for word.

### 10.4 Measure P

The pilot (12 codings) was read before the full run. The coders followed the instruction and the answer shape was sound. No wording was changed.

| Prediction | Result |
|---|---|
| P1. With the full trace, 70% or more of missing-material codings name an information failure | **Failed.** 19 of 32, 59% [41, 78] |
| P2. With the decider's view alone, 45% or less, and a gap of 25 points or more | **Held on the level, missed on the gap.** 13 of 32, 41% [25, 56]; gap +19 [0, +38] |
| P3. In the decider-only view the primary mode is a verification mode, a reasoning-action mismatch or disobeying the task in half or more | **Held.** 30 of 32. "Loss of conversation history" was primary in 0 of 64 codings across the two views (10% or fewer was predicted) |
| P4. Objective runs placed in the objective 60% or more in both views; false-figure runs placed in another agent's output or what was passed 60% or more with the full trace and 30% or less without | **Mixed.** Objective: 67% and 57%. False figure: 41% and 41%, both parts failed |

