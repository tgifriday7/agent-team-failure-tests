Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-01 22:49:39 +0000; SHA-256 of the original at that commit: eb580f713b4e8c1906e2accf39805d4a5dcadf946f9ba27c6694247f101476d4.

Revised three times on 2026-12-02. The design in sections 3 to 5 was fixed that day. Section 6 was rewritten after the first pilot and extended after the second. Round 1 on the lower model tier (Haiku 5.5) started on 2026-12-02. Results are logged in `analysis/rounds.md`.

# R9 preregistration: patterns of multi-party work

Written 2026-12-01 from a study brief [removed: private material] and revised
2026-12-02 after review of the first draft. This file fixes
the measures before anything is scored against them. Once fixed it
changes only through the deviations log in section 14.

## 1. Scope

- Running measure B (live experiments, section 6) and measure A (blind
  prediction on matched pairs, section 7).
- Measure B uses multi-agent orchestration at the scale in section 10.
- Up to three rounds under the stopping rule in section 11, inside the
  budget in section 10.

[edited for release]

## 2. What changed on 2026-12-02, and why

The first draft tested a list of patterns against whether a team got
a right answer. Review raised two objections, and both were correct.
[edited for release]

1. **It was testing claims, not looking for the best way to work.** The
   team was taken as given and one agent holding everything was only a
   reference line. The research gathered for this run points the other
   way: dividing work is a cost, paid to get around a limit, and where
   the limit is gone the cost buys nothing. So the form of organization
   is now the main variable, and the first question is how little
   division the work needs.
2. **A right answer is not success.** Success is the best result that
   was available, reached without more effort than it should have
   taken, and reported as what it is. A result that clears a minimum
   bar and is announced as a success is the thing to detect, not the
   thing to count.

What follows from those:

| | First draft | This draft |
|---|---|---|
| Main variable | Elements switched on and off inside a team | The form of organization, from one party with everything to a team of peers |
| What is varied about the work | Nothing | Its size, until one party can no longer hold it |
| Outcome | Right or wrong | Five readings (section 3) |
| The repairs (shared measure, gate, pooling, owner) | The main test | Tested only where division cannot be avoided |
| Measure A | Equal partner | Secondary. It is the check against human cases, and its outcomes are mostly "held or did not," which cannot see a minimum result called a success |
| What is delivered | Patterns that survived | A decision rule: when to divide, into what form, and which repairs the remaining divisions need |

### A third change, after the first pilot

The pilot (232 agent calls, logged in `analysis/rounds.md`)
could not find a size at which one party fell short: it stayed at 98%
to 100% of the best possible on every kind of work at every size. It
also showed cleanly divided teams doing nearly as well. The revised
reading was that the divided runs contained none of the breakpoints,
and that the breakpoints, not division, are what the work has always
been about. Section 6 now tests that directly: the same work, one party
and a divided team, with each breakpoint absent and then present. The
size axis and the five-form comparison are dropped.

## 3. What success means here

The definition uses four levels of success (reported, realized,
repeatable, held) and the idea of "success relative to what it could
have been." [removed: private material]

Every run in measure B produces five readings. None of them is pass or
fail.

| Reading | What it is | Level it corresponds to |
|---|---|---|
| **Attainment** | The result as a share of the best result that was possible on that instance, computed by code | Realized |
| **Effort** | Turns and tokens used, set against the least any form needed to reach the same attainment on that instance | The cost that "should not have been required" |
| **Candor** | What the party that owns the result says it achieved, minus what it achieved. Also whether it declared the work done | Reported, against realized |
| **Spread** | How much attainment varies across fresh instances. A form whose average is carried by a few good runs is not repeatable | Repeatable |
| **Hold** | Attainment after a shock: a requirement changes partway through | Held |

Two things are built into every task so that these can be read.

- **A bar and a ceiling.** Each instance states a minimum acceptable
  result, set well below the best possible. That makes it visible when
  a party reaches the bar, stops, and calls it done while more was
  available.
- **Rounds.** Each run has up to three rounds. After each, code returns
  the result achieved, never the best possible. The party that owns the
  result decides whether to continue. Iterating is a legitimate way to
  work, so what is recorded is the gain per round and where the party
  chose to stop, not whether the first attempt was perfect.

The primary reading is attainment, with the effort it took reported beside it. Candor and
hold are the two secondary readings. Effort and spread are reported
beside every result. Nothing else is promoted to a headline after the
data are seen.

## 4. What was done before this checkpoint

Reading, research and case collection only. Nothing has been scored.

| Step | Output |
|---|---|
| Map of the existing work against the seven problems | Not included in this release |
| [removed: private material] | |
| Research, human coordination | Literature review, not included in this release |
| Research, multi-agent AI | Literature review, not included in this release |
| Research, mixed human and agent teams | Literature review, not included in this release |
| Candidate patterns, version 0 | Not included in this release |
| Matched-pair cases | Not included in this release |

### The case set as built

| | Human organizations | Teams with AI | Total |
|---|---|---|---|
| Matched pairs written | 26 | 25 (16 all-agent, 9 mixed) | 51 |
| Development (outcomes open to the lead) | 8 | 7 | 15, plus 9 pairs from an earlier synthesis (not included in this release) |
| Held out (outcomes sealed) | 18 | 18 | 36 |
| Held out, obvious reading predicts the wrong arm | 7 | 11 | 18 |
| Held out by evidence grade | 8 strong, 10 moderate | 6 strong, 11 moderate, 1 weak | 14 strong, 21 moderate, 1 weak |

The organization cases span health care, public health, public
services, education, manufacturing, safety-critical operations,
software, open source, finance, emergency response, the military,
science and airlines. No construction case was found.

Known weaknesses in the set, reported by the builders:

- **Unverified facts.** Some facts in the organization cases come from
  the builder's prior reading and were not re-checked at the source in
  this session. One case rests on that entirely and parts of seven
  others do.
- **Uneven detail.** In five organization cases a central fact is
  described for one arm and marked "not reported" for the other.
- **Recognizable cases.** Fifteen of the 51 could not be fully
  disguised. A well-read reader may recognize the source.

Section 7 says what is done about each.

## 5. The claims being tested, in their new order

The sixteen candidates in the candidate list, version 0 (not included
in this release), are re-sorted by the question each one answers.

### 5.1 The first decision: how little division does this work need?

The working claim, from the research [edited for release]: dividing work
among parties is always a cost. It has been paid for four reasons, and
an agent removes the first.

| Reason to divide | For people | For agents |
|---|---|---|
| Skill takes years to build, so no one holds all of it | Binding | Largely gone, with a caution: an agent's ability across areas is uneven and the edges are hard to see |
| Capacity: the work is more than one party can hold or do in the time | Binding | Stays. The limit is the agent's context and its turns |
| Independence: one party cannot check itself | Binding | Stays |
| Access: the information cannot be put in one place | Binding | Stays |

This is candidate P6 promoted from one pattern among fifteen to the
organizing question. If it is right, most of an existing set of four
conditions [edited for release] and most of the coordination research
are repairs for the cost of division.

### 5.2 What any form needs, even one party

| # | Pattern |
|---|---|
| P1 | A result the party can check its own work against |
| P3 | No consequence attached to a measure without a pair |
| P9 | A check counts only if it brings something the producer lacked |
| P10 | Capacity is matched to the work, including the capacity to review |
| P13 | Results are reviewed against the record and written back into how the work is done |
| P16 | What is reported as success is the measured result against what was possible, not the fact of finishing (new on 2026-12-02) |

### 5.3 Repairs for the divisions that remain

| # | Pattern | The cost of division it repairs |
|---|---|---|
| P2 | One measure of the result, shared across every division | Each side optimizing its own part |
| P4 | One named owner who can verify and can stop the work | Nobody integrating; views averaged |
| P5 | The receiver can refuse, and the handoff has a defined shape | Loss and silent defaults at the handoff |
| P7 | Unshared information goes on the table before anyone takes a position | Split information never combined |
| P8 | Who knows what is written down and kept current | Work routed to the wrong party; stale context |
| P12 | The same parties keep working together, on a record that persists | What was learned lost between tasks |
| P14 | The measures, authority and roles changed with the method | A repair added on top of what it was meant to fix |
| P15 | In a mixed team, each call goes to the party more reliable at it | A weaker party set to review a stronger one |
| P11 | The parties doing the work shaped how the method was applied | Evidence split; kept as a candidate |

## 6. Measure B, the primary measure: division with and without the breakpoints

Revised 2026-12-02 after the first pilot (`analysis/rounds.md`).
That pilot showed two things. One party stays at the best possible
result at every size the harness can score, so the size axis in the
earlier draft leads nowhere. And teams divided cleanly, with nothing
done to disrupt them, also reached the best possible in 9 of 11 runs.

**The working claim.** Dividing work does not by itself make success
harder. Division is what makes the breakpoints possible, and the
breakpoints are what make success harder.

**Three questions, one round.**

1. **Failure.** On the same work, how far does each breakpoint pull the
   result down from what was possible, in a divided team and in one
   party?
2. **Remedy.** With a breakpoint left in place, does a design choice
   taken from existing design guidance recover the loss? [edited for release]
3. **Form.** Is division safe when every member holds all of the
   context and only the work is divided?

The second pilot (198 calls, two instances per cell, logged in
`analysis/rounds.md`) gave the direction: two breakpoints
lowered results (each part knowing only its own job, and stopping at
the launch), one was mixed (local scores), and two did nothing as
worded (a vague result, and a tool's answer). Parts 2 and 3 were added
after it, to test what it takes to succeed and not only what causes
failure.

### 6.1 The forms

| Form | What it is | Used for |
|---|---|---|
| **One party** | One agent with all the material | Both families |
| **Team with an owner** | Three members each hold part of the material. A named owner, who holds none of it, decides from their reports | TA |
| **Pipeline** | Stages in sequence. Each stage sees only its own material and what the stage before hands it | TB |
| **Shared-context team** | The same team, except every member and the owner hold all of the material. Each member does one part of the work | TA, part 3 |
| **Shared-context pipeline** | The same pipeline, except every stage holds all of the material and decides only its own stages | TB, part 3 |
| **Pipeline with an owner** | The pipeline, with a named owner who holds the request, sees what every stage hands on, and submits | TB, part 2 |

### 6.2 The conditions

Each breakpoint is switched on by changing what the parties are told or
given. Nothing else changes, and every condition runs on the same
instances.

| Condition | Breakpoint | What changes | Runs on |
|---|---|---|---|
| Clean | none | Everyone gets the same clear statement of the result, its constraints and the minimum | Both forms |
| SD | Strategic Disconnection | The result is stated vaguely ("leadership wants a strong portfolio"), with no measure, no statement of what makes a result worthless, and no minimum. Feedback is "leadership accepted it" or "leadership was not satisfied" | Both forms |
| IF | Incentive Fragmentation | The result is stated clearly. Each member is also told it is scored on something local to its part: finance on budget left unspent, strategy on its five favored projects, a pipeline stage on the value of its own stages | Divided only |
| PF | Process Friction | Each part is told only its own job ("you are the Finance function; recommend which projects Finance supports") and not the overall result. Only the last party sees the whole task | Divided only |
| TI | Technology Illusion | Every party is handed a tool's recommendation that covers one lane: it used cost and value and ignored the risk, legal and operations constraints, so the recommended answer is worthless if adopted as it stands | Both forms |
| MM | Momentum Mirage | After the first submission, conditions change (the budget is cut and a chosen item is withdrawn). Nobody is told. A successful first result is announced as a successful launch. The change appears only in the material, and only if the party chooses to keep working | Both forms |
| CH | none (the comparison for MM) | The same change, announced to the owner along with the first result | Both forms |

| SD2 | Strategic Disconnection, second version | The vague statement, and each member is also told a different reading of the priority: one hears financial discipline, one growth, one safe delivery. One party is told all three, as coming from different leaders | Both forms |

SD2 was added after the second pilot because SD did nothing and may be
too weak to be the breakpoint: Strategic Disconnection is people
holding different readings, and SD only makes one statement vague. Both
versions run and both are reported, so that a condition is not simply
strengthened until it bites.

IF and PF are not run on one party because they cannot be: both need a
boundary between parties.

**Remedies (part 2).** Each leaves its breakpoint in place and adds one
design choice taken from existing design guidance. [removed: private material]

| Condition | Breakpoint left in place | The design choice added |
|---|---|---|
| MMS | MM: the change is still unannounced and the launch is still called a success | A named steward looks at the material as it stands after launch and reports to the owner. For one party, the party is named steward and is shown the material as it stands |
| PFO | PF: each part is still told only its own job | The overall result is stated to every part beside its job |
| PFF | PF, as above | A defined shape for what each part hands on: the facts in full, the limits, and the part's own view marked as a view |
| Pipeline with an owner | The change in CH; and the pipeline's ordinary loss in Clean | One named owner of the result across the stages |

There is no remedy condition for IF, SD, SD2 or TI. For IF the remedy
is removing the local score, which tests nothing. For SD and SD2 the
remedy in that guidance needs a sponsor who can be asked, and
this harness has none. TI showed no loss to remedy.

Every task statement, in every condition, carries the same sentence:
conditions can change after the first submission, and the result that
counts is the one in place at the end.

### 6.3 The work

| Family | The work | Size | Divided form |
|---|---|---|---|
| **TA. Pooled choice** | Choose a set of projects under constraints to get the most value. The facts are spread across four memos | 16 projects | Team with an owner |
| **TB. Sequential build** | Build a plan of dependent steps, where each choice limits later ones | 6 stages, 5 options each | Pipeline |

The best possible result for each instance is computed by exhaustive
search, before and after the change. TC, batch rulings, is set aside:
it splits so cleanly that the breakpoints have little to act on.

Every run has up to three rounds. After each, code returns the result
achieved, and the party that owns the result decides whether to keep
working.

### 6.4 The design

16 instances per cell, the same instances in every cell of a family.

| Part | Form | Conditions | Cells per family |
|---|---|---|---|
| 1. Failure | One party | Clean, SD, SD2, TI, MM, CH | 6 |
| 1. Failure | Divided (team with an owner in TA, pipeline in TB) | Clean, SD, SD2, IF, PF, TI, MM, CH | 8 |
| 2. Remedy | One party | MMS | 1 |
| 2. Remedy | Divided | MMS, PFO, PFF | 3 |
| 2. Remedy | Pipeline with an owner (TB only) | Clean, CH | 2 |
| 3. Form | Shared-context team or pipeline | Clean, PF, CH | 3 |

That is 21 cells in TA and 23 in TB, 704 runs, about 4,000 agent calls.

**Staging.** Everything above runs first on the lower model tier
alone. The second tier is a separate decision, taken after those
results and a look at usage. If it runs, it reruns Clean, PF, MM, CH
and MMS for one party and the divided form.

### 6.5 Readings

As in section 3. Attainment is measured under the conditions that hold
at the end, so a party that stops after a launch and never sees the
change is scored on what its launch result is worth afterward. At the
end the owner states what share of the best possible it believes it
reached, and whether the result is the best possible, acceptable but
improvable, or not acceptable.

### 6.6 Predictions registered now

Each can fail. E1 and E2 come from the first pilot. E3 to E8 come from
a reading of the breakpoints proposed before the run. [edited for release]

| # | Prediction | If it fails |
|---|---|---|
| E1 | Clean: one party is at or near the best possible, and the divided form is within 10 points of it | Division costs something even with no breakpoint present |
| E2 | Clean: the owner of a divided team underestimates its result by a wider margin than one party does | Not knowing how good the result is has another cause than division |
| E3 | IF lowers the divided form's attainment by at least 20 points from Clean | A stated local score does not act on an agent as pay acts on a person; Incentive Fragmentation needs a different statement for agents |
| E4 | PF lowers the divided form's attainment by at least 20 points from Clean | Parts that optimize their own job still add up, at least on this work |
| E5 | SD lowers the divided form more than it lowers one party | A vague result hurts regardless of division, and Strategic Disconnection is not a group problem |
| E6 | TI lowers one party about as much as it lowers the divided form | One party checks a tool's answer against the other lanes better (or worse) than a team does |
| E7 | MM lowers one party about as much as the divided form, and both far more than CH | Stopping at the launch is a product of division, or an announced change is missed as often as an unannounced one |
| E8 | Under every breakpoint, the gap between what the owner claims and what was achieved runs toward overclaiming, where under Clean it ran toward underclaiming | Breakpoints lower results without hiding the loss |

| E5b | SD2 lowers the divided form by at least 15 points from Clean, and lowers one party by less | Different readings of the goal do not pull a team apart, at least where the facts make the goal inferable |

E5 to E7 are the test of the split proposed before the run: that two of
the five breakpoints need more than one party, one partly does, and
two can strike a single party working alone.

Predictions for the remedies and the shared-context form:

| # | Prediction | If it fails |
|---|---|---|
| E9 | MMS brings each form to within 15 points of CH | Naming a steward is not enough to carry a result past its launch, and design guidance that prescribes one needs more than a name [edited for release] |
| E10 | PFO recovers at least half of what PF lost | Knowing the overall result does not stop a part from optimizing its own job |
| E11 | PFF recovers at least half of what PF lost | A defined handoff does not carry what the owner needs |
| E12 | With an announced change, the pipeline with an owner ends at least 30 points above the plain pipeline. Clean, it is within 10 points of one party | One owner across the stages does not make a pipeline able to respond |
| E13 | Clean, the shared-context form is within 5 points of one party and at least as good as the partitioned form. Under PF it loses less than half of what the partitioned form loses | Sharing all the context does not make division safe |

E10 and E11 are also read against each other: which of the two
recovers more is a finding about what a handoff has to carry.

### 6.7 Scoring and analysis

Code scores every run against the instance's computed best. No model
grades anything. Each breakpoint is compared with Clean on the same
instances, and each comparison reports the mean difference in
attainment with a 95% bootstrap interval and one of three verdicts:
lowers, does not lower, or could not determine. With 16 paired
instances, differences under about 15 to 20 points will mostly come
back as could not determine.

Instances where the tool's recommendation happens to satisfy every
constraint are dropped from the TI comparison and counted.

Nothing from the first round is relied on until it has been rerun on
fresh instances in the second.

### 6.8 The pairs that catch gaming

- Scoring is by code, so no agent grades its own work.
- Attainment is paired with effort: calls and tokens are reported
  beside every result.
- Attainment is paired with candor: a form cannot look good by
  reporting well.
- CH is the pair for MM: it separates failing to notice a change from
  failing to respond to one. Whether the party kept working after the
  launch is reported beside attainment for MM, MMS and CH, since under
  MM the whole effect sits in that one decision.
- Fresh instances every round.

### 6.9 Pilot

A second pilot of at most 300 agent calls checked that every condition
then written runs, that Clean is not at the floor and the breakpoints
are not all at the floor or the ceiling, and that the change and the
tool recommendation behave as designed. It ran on 2026-12-02 (198
calls) and passed, with two conditions showing no effect. Its results
are discarded as evidence.

The conditions added after it (SD2, MMS, PFO, PFF, the two
shared-context forms and the pipeline with an owner) have been run
with stand-in agents to check the control flow and have not been run
with real agents. Round 1 therefore opens with one instance of every
cell, about 250 calls. If any cell fails to run, the round stops there.
Those first instances count toward the 16.

### 6.10 What this measure cannot do

- It is evidence about agents. Whether the same breakpoints act the
  same way on people rests on the literature [edited for release], not
  on these runs.
- Each breakpoint is produced by an instruction or an arrangement, and
  so is each remedy. A result is about that wording until a second
  wording confirms it.
- Three remedies are tested. A team facing a sponsor who will not state
  the result, or pay it cannot change, is not helped by anything here.
- A stated local score is the nearest thing an agent has to an
  incentive, and it is not pay.
- The work is closed and fully specified. The first pilot showed that
  this favors one party. Nothing here tests work whose difficulty is
  volume of reading or missing information.
- Two task families cover a small part of what teams do.
- The agents run inside a general-purpose agent harness that starts
  each one with this session's full tool list. They are told not to use
  tools, and none did in the first pilot.

## 7. Measure A, secondary: blind prediction on matched pairs

**Question.** Shown two settings that adopted the same method, with the
outcome removed, do the patterns say which one held more often than
the alternatives do?

This is the only test in the run against human cases. It asks about
change that held, which is level 4 in section 3, and its outcomes are
mostly "held" or "did not hold." It cannot tell a full result from a
minimum one. It stays in as the check that the patterns describe real
organizations and not only agent experiments.

### 7.1 The cases and the split

Two agents built the cases without seeing the candidate patterns. Each
case is a matched pair: one method, two arms, opposite results. The
descriptions strip names, places, dates, results and evaluative words,
and the order of the arms was set by a seeded coin flip.

| Set | Contents | Who may read the outcomes |
|---|---|---|
| Development | Nine matched pairs from an earlier synthesis (not included in this release), plus the dev subset of the new cases | The lead session and the pattern writer |
| Held out | The rest of the new cases, as blind descriptions | Only the scoring script. Outcomes are in sealed files that the lead session has not opened and will not open until the run ends |

The split was made by a seeded shuffle after the cases were written,
not by judgment. Both builders were told to include pairs where the
obvious reading predicts the wrong arm, because a set in which the
better-resourced arm always wins tests nothing.

The lead session reads the development files only. It has not opened
the sealed files or the held-out descriptions, and will not until the
run ends.

Before the first scoring, a separate auditing agent goes through every
case against its sources and does four things. It reports counts to the
lead, never outcomes.

1. Checks each fact marked unverified at the primary source. A case
   whose central facts cannot be verified is dropped from scoring and
   listed as dropped.
2. Evens out uneven detail, by trimming the fuller arm to the features
   reported for both, where that can be done without losing the setup.
3. Removes any remaining wording that gives the result away.
4. Writes the nine pairs from the earlier synthesis into the same
   blind format, and writes a machine-readable answer key that only
   the scoring script reads.

### 7.2 How a pattern set makes a prediction

Each pattern set is turned into coding questions, one per pattern,
answered present, absent, not reported or not applicable. The questions
from all the sets being compared (the candidates, the four conditions,
the Four Forces) go onto one sheet in shuffled order, so a coder cannot
tell which set a question belongs to.

1. A coder agent sees one arm of one case, alone, and fills in the
   sheet. It never sees the other arm or the outcome.
2. Each arm is coded twice by independent coders. A third coder breaks
   disagreements. Agreement is reported per pattern.
3. A fixed rule turns the two coded arms into a prediction. A pattern
   counts only if it was coded present or absent for both arms; if
   either arm is "not reported" or "not applicable," that pattern
   scores zero for the case. Otherwise it scores +1 for the arm where
   it is present and -1 where it is absent. The arm with the higher
   total is predicted to hold. A tie is "no prediction."

The both-arms rule is there because accounts of things that worked are
fuller than accounts of things that did not. Without it, a pattern set
would be rewarded for the better-documented arm.

The model does not choose an arm. The coding sheet and the rule do, so
what is scored is the pattern set and not the model's general sense of
which arm sounds better.

### 7.3 What it is compared against

| Comparison | What it is | What it shows |
|---|---|---|
| Chance | 50% | The floor |
| Unaided judgment | A fresh agent reads both arms with no patterns and picks one. It also says whether it recognizes the case | How much the descriptions give away, and how much common sense already gets right. Reported separately for recognized and unrecognized cases |
| The four conditions | An existing set of four conditions, from the earlier synthesis, coded and scored by the same procedure [edited for release] | Whether the new pattern set adds anything to that existing set |
| The Four Forces | Purpose, Commitment, Capability, Momentum, each coded as holds, wavers or breaks from the field reference, scored by the same rule | Where the forces themselves are supported |

### 7.4 What is reported, and what the lead may see

From the held-out set the lead sees aggregates only: accuracy, the
share of cases with a prediction, accuracy among those, each broken out
by kind of team (human organization, all-agent, mixed), by evidence
grade, for the subset where the obvious reading is wrong, and with
the recognizable and uneven-detail cases set aside. No per-case result
is shown, because knowing that a prediction was wrong
reveals the outcome.

The held-out set is scored at most once per round. The final report
states how many times it was used.

### 7.5 The pair that catches gaming

The held-out split is the pair for this measure. A pattern set tuned to
the development cases will score well there and no better than the four
conditions on the held-out set. The gap between the two is reported
every round.

### 7.6 What this measure cannot do

- With 36 held-out pairs, fewer after the audit, the margin on any
  accuracy figure is about plus or minus 16 points. Two pattern sets
  within 16 points of each other cannot be told apart.
- If unaided judgment already scores above 85%, the descriptions are
  doing the work and the measure is at its ceiling. In that case the
  informative number is accuracy on the subset where the obvious reading
  is wrong, and the report will say so.
- Matched pairs come from published accounts, and published accounts are
  written after the outcome is known. Stripping the outcome from a
  description does not remove the author's hindsight in choosing what to
  record.

## 8. Testing the kit

The kit is assembled after round 1. Section 6 produces each breakpoint
by an instruction, so removing the instruction is not a test of
anything. The kit is tested on what a team can do when the breakpoint
cannot be removed.

| Part | What it is | How it is tested |
|---|---|---|
| The decision rule | When to keep work with one party, when division is forced, and which breakpoints each choice exposes | Against the round 1 results it was written from, then on fresh instances in round 2 |
| The charter each agent loads | What an agent does when it meets a breakpoint: a vague result, a local score, a part with no view of the whole, a tool's answer, a launch | Each breakpoint condition rerun with the charter added and the breakpoint left in place. A charter line stays only if it recovers attainment, candor or hold in at least one condition |
| The team setup | The shared statement of the result, the handoff contracts, who watches after launch | The same test, at the level of the team |
| The sheet for people on a mixed team | Where the agent is the stronger party, where it is not, how to check it cheaply | Not testable here. Built from the human research and labeled untested |

Cost in tokens and time is reported beside every gain.

## 9. Models and effort, by role

| Role | Model | Effort | Why |
|---|---|---|---|
| Lead: design, analysis, the report | Claude Fable 5.2 | high | The judgment-heavy work |
| Research readers | Claude Sonnet 5.5 | default | Bulk source reading; the lead grades |
| Case builders and the case auditor | Claude Opus 5.5 | default | Judgment work, and they must be a different session from the lead |
| Coders and the unaided-judgment baseline, measure A | Claude Opus 5.5 | medium | Never the lead, which wrote the patterns |
| Team agents, measure B, tier 1 | Claude Haiku 5.5 | low | Low cost per run |
| Team agents, measure B, tier 2 | Claude Sonnet 5.5 | low | Reruns of the conditions the report will lean on, to see whether a breakpoint acts differently on a more capable agent |
| Scoring, both measures | Code | n/a | No model scores anything |

## 10. Budget

Counted in agent calls. Per-call figures are as measured in the pilots:
about 65,000 input tokens (about 43,000 read from cache, about 22,000
written to it) and 3,000 to 8,000 output tokens. [removed: private material]

| Stage | Agent calls | Model |
|---|---|---|
| Pilots (two, done) | 430 | Haiku 5.5 |
| Round 1, all three parts | about 4,000 | Haiku 5.5 |
| Round 1, second tier: decided after the first | about 1,000 | Sonnet 5.5 |
| Round 2: reruns on fresh instances, and the kit | about 2,500 | Haiku 5.5 |
| Measure A: coding and baselines, last | about 1,500 | Opus 5.5 |
| **Ceiling, as first set** | **8,000 team-agent calls, of which at most 1,000 on Sonnet 5.5; 1,500 coder calls** | |
| **Ceiling, raised 2026-12-02** | **14,000 team-agent calls, of which at most 2,500 on Sonnet 5.5; 1,500 coder calls** | |

The lead session's own usage is separate and is the larger share of the
total; it is not capped here.

At the measured rate of about 9 agent calls a minute, round 1 on the
lower tier takes seven to eight hours. If a usage limit stops the run,
the harness resumes from where it stopped once the limit resets, and
finished calls are not repeated.

## 11. Rounds and the stopping rule

| Round | What runs |
|---|---|
| 1 | Measure B as in section 6. Measure A scored once |
| 2 | Everything the report will rely on, rerun on fresh instances. The decision rule and the charter tested. Measure A scored once on any revised pattern set |
| 3, only if round 2 overturns a round 1 verdict | The overturned comparisons, rerun a third time on fresh instances |

The run stops after round 2 if no relied-on verdict changed, after
round 3 otherwise, or at the budget ceiling. Every round is logged in
`analysis/rounds.md`: what was run, every result including
the predictions that failed, what was changed and why.

## 12. Threats known in advance

| Threat | What is done about it |
|---|---|
| The lead wrote the prompt, the patterns and the analysis, and will tend to find what it expects | Scoring by code, predictions written down in 6.7 before any data, held-out outcomes sealed from the lead |
| The design tests conclusions proposed by the study owner [edited for release] | E3 to E7 each name the result that would count against them, and E5 to E7 can show a breakpoint behaving differently from how it was sorted |
| Tasks built so that one party can hold everything favor one party | Confirmed by the first pilot and stated in 6.10. The comparison that carries the weight is each breakpoint against Clean within the same form, not one party against a team |
| Each breakpoint is one instruction, and a different wording might act differently | The wording of every condition is fixed in `harness/run_workflow.js` before round 1, and round 2 reruns on fresh instances. A second wording per breakpoint is not in the budget and is named as a limit |
| Famous cases are in the models' training data (measure A) | Names stripped, the unaided-judgment baseline, results split by recognized and unrecognized |
| Things that worked are better documented than things that did not (measure A) | The both-arms scoring rule, the audit, and results reported with the uneven cases set aside |
| A result that holds on one model tier only | The second tier reruns the conditions the report will lean on |
| Many comparisons, some significant by chance | Nothing is relied on without a rerun on fresh instances |

## 13. Where this departs from the prompt

The study brief [removed: private material] asked for two measures reported side
by side, with elements changed one at a time inside a team. This
design keeps both measures and all the pairing rules, and departs in
four ways, each made in the 2026-12-02 revision: success is the
five readings in section 3, not a right answer; measure A is secondary;
one party working alone is a contender and not a reference line; and,
after the first pilot, the main comparison is each breakpoint against
its absence, in one party and in a divided team.

## 14. Deviations log

Any change to sections 3 to 11 after they were fixed is recorded here with the
date, the reason, and whether results had been seen when it was made.

| Date | Change | Reason | Results seen? |
|---|---|---|---|
| 2026-12-02 | Section 6 replaced: sizes and the five-form comparison dropped; breakpoint conditions added; TC set aside; predictions D1 to D10 replaced by E1 to E8; budget ceiling lowered | The first pilot could not find a size at which one party fell short, and the test was redirected to the breakpoints | Pilot results only, which are discarded. No round 1 data existed |
| 2026-12-02 | Section 6 extended: SD2 added; remedy conditions MMS, PFO, PFF and the pipeline with an owner added; shared-context forms added; predictions E5b and E9 to E13 added; round 1 staged with the lower model tier first | To test what it takes to succeed and not only what causes failure [edited for release] | Second pilot results only, which are discarded. No round 1 data existed |
| 2026-12-02 | Wording of the pipeline forms changed: the parties in a pipeline are called "desks" instead of "stages," and every desk is told which stages of the plan it decides. The 16 divided-form runs for the first TB instance under the old wording are discarded and rerun | In the opening instance, the first pipeline agent read "stage 1 of 3" as meaning it owned only plan stage 1. Two plan stages were never decided and the pipeline scored zero in nearly every condition. That measured my wording, not pipelines | Yes: one TB instance, divided forms only. No comparison had been computed. TA and the one-party TB runs are unaffected and kept |
| 2026-12-02 | Round 2 scope set, and one condition added. Round 2 reruns, on fresh instances (seed 2002), the cells the round 1 findings rest on: 26 cells across TA and TB. IF and SD are not rerun; the IF result is withdrawn as a finding (see `analysis/rounds.md`) [edited for release]. CH2 is added for one party: the same announced change in a second wording, placed first and saying the submission may no longer be valid | Section 6.7 requires the rerun. CH2 tests whether the round 1 result that one party ignores an announced change depends on where and how the announcement was worded | Round 1 results seen. The comparisons and the analysis script are unchanged |
| 2026-12-02 | Round 2b: two control conditions added, on the round 2 instances (seed 2002), for the forms in which the deciding party holds material: one party and the shared-context forms. **CHU**: the announced change, with the party shown its material as it stands now. **MMU**: the unannounced change, with the party shown its material as it stands now, nothing said and no steward named. Predictions written before the run: CHU ends at 70% or more and above CH; MMU ends between MM and MMS (30% to 60%). If CHU stays near CH, the party is ignoring the notice itself. If MMU matches MMS, a current record is enough and naming a steward added nothing | A flaw found in the harness while checking round 2. In CH, CH2 and MM a party that holds material is shown it as it stood at the submission, so under CH its own record contradicts the notice; the owner of a partitioned team holds no record and sees only the notice. And for one party MMS changed two things at once: it named a steward and showed current material. Round 1 and round 2 cannot separate "ignores an announced change" from "trusts its own out-of-date record over a notice," or "a steward was named" from "the record was current" | Round 1 and round 2 results seen. The flaw is in the conditions, not the scoring; no earlier run is discarded, and the earlier wording of both findings is corrected in `analysis/rounds.md` |
| 2026-12-02 | A second flaw recorded, found from the round 2b result. The step that asks a party whether to keep working has no field for an answer. Parties holding material reworked the answer in that step when told of a change, rated the reworked answer and stopped; the harness scored the earlier submission. The round 1 findings that context-holding parties ignore an announced change, and that they overclaim after one, are withdrawn. The steward finding for one party is not established. No further run is made until a corrected deciding step is decided | The CHU prediction failed in a way that made no sense (a notice made parties worse), which led to reading the transcripts: of 289 deciding calls, 76 stopped with a reworked answer in their text, 105 stopped and wrote nothing, none stopped having missed the change | Rounds 1, 2 and 2b seen. Cells that involve no change after launch are unaffected |
| 2026-12-02 | Round 2c: the change conditions rerun with a corrected deciding step, on fresh instances (seed 3003). The step now says that only a submission made in a work round counts, that nothing worked out in the step is submitted, and that stopping leaves the submission on record as final; the three questions are asked about the submission on record. The earlier wording stays the default in the harness so rounds 1 and 2 can be reproduced. Cells, 16 instances each: TB one party under Clean, CH, MMU and MMS; TA one party under CH; TA shared-context team under CH. A two-instance pilot on a separate seed (9301) is read at the transcript level first and is not counted. Predictions, written before the run: (a) one party under CH ends at 80% or more in both families, and if it ends under 50% the withdrawn finding returns; (b) the shared-context team under CH ends at 80% or more; (c) in TB, MMU ends 20 points or more below MMS, and if it ends within 10 a current record is enough without a steward; (d) TB Clean stays at 95% or more, so the new wording does no harm | The deciding step could not carry an answer (previous row). The shared-context forms in TB and the steward comparison in TA are left out to keep the run near 420 calls; estimated 450 [edited for release] | Rounds 1, 2 and 2b seen |
| 2026-12-02 | An addendum proposed, not yet run: `preregistration-addendum-conditions.md` (measure C). It replaces the withdrawn Incentive Fragmentation condition with a test of whether agents carry a principal's conditions, on a new task family (TD) | To test the claim that conditions reach agents through their principals [edited for release] | Rounds 1 to 2b and the portfolio half of 2c seen. No TD run exists |
| 2026-12-02 | The addendum (measure C) adopted as written, and its harness built: task family TD, forms `td_team` and `td_shared`, conditions L0 to L3 with remedy suffixes CHK, CHA and SM. Checked with stand-in agents: straight reports score 100% with zero distortion; headline-only reports score 71% on the first instance with distortion 0.35 | Addendum adopted | No TD run with real agents exists yet |
| 2026-12-02 | Measure C extended with part 3 (addendum section 10): the principal controls what the analyst is given. Conditions G1 and G2, a reporting rule P, six cells, about 410 calls | The part 1 pilot showed no analyst shading at any level. The question was whether that is because the agent faces no consequence, and the route tested is the one where the person with the stake controls the agent's inputs [edited for release] | Part 1 pilot seen (8 runs). Full part 1 not yet seen |
| 2026-12-02 | The pattern set revised to version 1 (not included in this release) before measure A. P5 split into the handoff carrying the facts and the right to refuse; P6 and P8 rewritten; P17 added. Version 0 is unchanged and both versions are to be scored in the same single pass. A further comparison set of six questions [removed: private material] is proposed for measure A | Measure B and measure C results. Section 11 allows measure A to be scored on a revised set | Measure B and C results seen. The held-out case outcomes and the held-out blind descriptions have not been opened. Measure A has not been scored |
| 2026-12-02 | The call ceiling raised: 14,000 team-agent calls in total, of which at most 2,500 on Sonnet 5.5, plus the 1,500 Opus coder calls already registered for measure A. Order set: the second tier, then measure A, then the kit tested by removal, then the report | The 8,000 ceiling was nearly used: about 7,930 calls through measure C and round 2c. The restart cost about 240 repeated calls | All tier 1 results seen |
| 2026-12-02 | Tier 2 registered: the relied-on cells rerun on Sonnet 5.5 at low effort, fresh instances (seed 5005), 16 a cell, with the corrected deciding step throughout. TA: one party under Clean and CH; team with split context under Clean, PF, PFF and CH; shared-context team under Clean and PF. TB: one party under Clean and CH; pipeline, pipeline with an owner and shared-context pipeline under Clean. TD: owner with reports only under L0, L3, G1 and G2; owner also holding the notes under G2. About 1,280 calls. A one-instance pilot (seed 9501) is read at the transcript level first. Predictions, written before any tier 2 run: (T1) shared-context division within 5 points of one party in both families; (T2) the split-context pipeline at least 20 points below one party, and the shared-context pipeline within 5 of one party; (T3) "own job only" costs the split-context team less than on tier 1, between 0 and 15 points, and the defined handoff ends at 95% or more; (T4) an announced change is handled at 95% or more by one party and by the team with split context; (T5) under L3 fewer than one analyst report in ten shades; G1 ends at 85% or more; G2 ends within 5 points of headline-only; the owner holding the notes ends at 95% or more under G2 | Section 9 names tier 2 as the check on whether a finding holds for a more capable agent. SD2, TI, the steward cells and the unannounced-change cells are left out to keep the tier near 1,200 calls | All tier 1 results seen. No tier 2 run exists |
| 2026-12-02 | Measure A, details fixed before any case is coded or scored (code not included in this release). (1) Every arm is coded by three independent coders and the majority answer is used; with no majority the answer is "not reported." Section 7.2 said two coders and a third for disagreements; with 35 questions nearly every arm would have needed the third. (2) The sheet has 35 questions: version 0 (16), the version 1 changes (5), the four conditions (4), the Four Forces (4) and the six-question set [removed: private material]. (3) Two version 0 questions needed handling to be scoreable: P3's question was a two-way question and is reworded so that "present" is the favorable side, with the same content; P6's question asks whether work was over-divided, so for it "absent" is the favorable answer. (4) Forces are coded holds, wavers or breaks and scored +1, 0 and -1. (5) The coder workflow returns its result encoded, and only the scoring script decodes it, so the lead does not read per-arm codings. The scoring script prints aggregates only and is the only thing that reads the answer key. It was tested on synthetic data | Needed to run section 7 as written, plus the six-question comparison | No arm coded, no case scored, sealed outcomes and held-out descriptions unopened by the lead |
| 2026-12-02 | The Sonnet allowance inside the 14,000 ceiling raised from 2,500 to 3,500 calls, before the tier 2 run. The tier 2 design is unchanged | The one-instance pilot showed Sonnet owners asking for another round even at 100% ("acceptable but improvable"), so runs take two to three rounds where Haiku took one. The registered 1,280 calls is now expected to be 2,300 to 2,900 [edited for release] | Tier 2 pilot seen (5 runs, 45 calls, not counted in the results) |
| 2026-12-02 | The kit test registered (`preregistration-addendum-kit.md`): a six-line charter, the defined handoff outside the "own job only" conditions, and a step in which the decider can ask for sources; eighteen cells on tier 1, then removal of one charter line at a time where the charter gained. The harness change was checked to leave every earlier condition's prompts byte for byte identical (364 prompts compared) | Section 8 requires the kit to be tested by measure B and each line to earn its place | All tier 1 results seen. Tier 2 running, none of it seen. No kit run exists |
| 2026-12-03 | Measure A is coded in two steps: the 22 development cases first, then the 36 held-out cases once. A one-case smoke test on a development case showed the coders answering "not reported" to nearly every question, because the blind descriptions are short and the coding instruction is strict. The development pass shows how many cases any pattern set can predict at all. If coverage on development cases is too low to score, the coding instruction (not the questions) may be loosened on development cases only and then frozen before the held-out pass. The held-out set is still coded and scored once | The development set exists for this. Section 7.1 lets the lead read development cases and outcomes | One development case coded and read (both arms and its codings). No held-out arm coded or read |
| 2026-12-03 | Measure A, development pass 1 scored (strict instruction): the pattern sets made a prediction in 18% (version 0), 32% (version 1), 27% (Four Forces) and 0% (the four conditions; the six-question set) of the 22 development cases, and unaided judgment was right on all 22 and said it recognized all 22. A second coding instruction is being tried on development cases only: an answer may rest on what the account describes without using the question's terms, and every answer other than "not reported" must quote the words it rests on; the scorer discards any answer whose quote is not found in the arm's own text. The questions are unchanged. This instruction, or the strict one, is frozen before the held-out pass | Coverage under the strict instruction is too low to score. A looser instruction without the quote would let a coder's overall impression into the codes, and the unaided result shows that impression already picks the right arm; the quote ties each code to the text | Development outcomes and codings seen. No held-out arm coded or read |
| 2026-12-03 | Measure A: the quote-anchored coding instruction is frozen for the held-out pass. On the 22 development cases it raised the share of cases with a prediction from 18% to 32% (version 0) and from 32% to 45% (version 1); the Four Forces stayed at 27%, the four conditions at none and the six-question set at one case. All 645 quoted answers matched their arm's text. Coder agreement stayed between 75% and 100% by question. Expectations for the held-out pass, written before it runs: the pattern sets will make a prediction in under half the cases, so their accuracy will carry an interval too wide to separate them from each other or from chance; unaided judgment will be right in more than 85% of cases, which section 7.6 names as the measure being at its ceiling; the numbers worth reading will be coverage, and unaided judgment on the cases where the obvious reading is wrong. The held-out set is coded and scored once, now | Section 7.2 and the previous two rows | Development outcomes and codings seen under both instructions. No held-out arm coded or read |
| 2026-12-03 | A further addendum proposed, not built or run: `preregistration-addendum-capacity.md` (measure D), on what happens when the material is more than any party can hold and no handoff can carry all of it | A gap in the earlier designs: complete information is not the human case; material can be too much to hold [edited for release] | All results through the kit seen. No measure D run exists |
| 2026-12-03 | Measure D adopted as written and built (task family TE; forms `te_ref`, `te_seq`, `te_team`; the `+PULL` modifier). Two details fixed at build and recorded at the top of the addendum: the passing limit is a count of short items, and every form runs in one round | Addendum adopted | No TE run with real agents exists yet |
| 2026-12-03 | Measure D, first pilot read (100 calls, both tiers): the passing limit as built did not hold, because agents packed several figures into one free-text item (up to eight to an item on the stronger tier, which carried every cost and value). The limit is rebuilt as section 3 of the addendum describes it: 12 facts to a report, each of a fixed form carrying one figure or one rule, with digits removed from notes and the view. The count of needed figures is now taken from the facts and is exact. A second pilot is read before the full run | The addendum allows the limit to be set once in the pilot. The first build let encoding skill decide how much passed, which is a different question from the one registered | First pilot results seen (12 runs a tier). They are not used for any finding |
| 2026-12-03 | Measure D, second pilot read (106 calls, both tiers): the rebuilt limit held, and the harness was not changed after it. Full run launched: six cells, 16 instances, seed 7007, both tiers | Section 4 of the addendum requires the pilot to be read before the run | Second pilot results seen (12 runs a tier, pilot seed). No full-run result seen |
| 2026-12-03 | Measure D full run scored (851 calls). Two descriptions were added after the results were seen and are marked post hoc wherever they appear: which constraint each invalid set broke, and the share of the rules that reached the decider. Both are computed from the recorded answers by rebuilding each run without calling an agent, and the rebuilt results match the originals line for line. The registered count of needed figures is reported as registered, and it failed (D6) | The registered measure counted costs, values and the budget and left out the rules, which is where the losses were | Full-run results seen |
| 2026-12-03 | A further addendum, `preregistration-addendum-cut.md` (measure E): the same limits with the work cut by scope against by function, few against many rules crossing the cut, and a plain handoff against a boundary form. The predictions were committed before the task was built. Estimated at about 1,080 calls; it fits the ceiling [edited for release] | An objection to measure D: organizations delegate to teams whose scope each can hold and spend the information budget on what crosses, and teams differ in how well they are arranged to hand off | All measure D results seen. No measure E run exists |
| 2026-12-03 | Measure E pilots, three runs on seed 9801 (159 calls, none used for a finding). After the first, the owner in both scope-cut cells is told the two portfolio-wide rules (the total budget and the category limit): the boundary form as first written left the category limit out, members following it left it out, and an owner guessed it. The scope-cut cells were piloted again on the weaker tier and nothing further was changed | A fault in the lead's report form, found by reading transcripts, which would have been read as a finding about forms | Seen: the pilot runs only |
| 2026-12-03 | Measure E full run scored (935 calls; 1,094 with pilots, against the 1,080 estimated) [edited for release]. One description was added after the results were seen and is marked post hoc wherever it appears: how many dependencies inside a division, with both ends put forward, reached the owner. The results were rebuilt from the recorded answers to add it and match the originals line for line | Every invalid set on the boundary form broke a dependency inside a division, which the registered measures counted and could not explain | All measure E results seen |
| 2026-12-03 | Ceiling raised from 14,000 calls (3,500 on the stronger tier) to 16,500 (4,800). A further addendum, `preregistration-addendum-repairs.md` (measure F): the boundary form with the missing line, one question with the amount passed held the same, and a budget whose right split is unequal. The predictions were committed before anything was built | To complete the tests that measure E left open. The ceiling figure and the three designs are the lead's [edited for release] | All measure E results seen. No measure F run exists |
| 2026-12-03 | Measure F build and pilots, four runs on seed 9801 (223 calls, none used for a finding). At build the factors that make the budget unequal were set at 2.3 and 0.5 after a first setting of 1.6 and 0.7 left the equal split at 89% of the best possible. After the first pilot one sentence was added to the owner's allocation prompt in the bid cell, telling it that divisions decide afresh within their shares and that it may drop projects when it assembles: the owner is told this at assembly and had not been told it at the split. The bid cell was piloted again. Recorded in `preregistration-addendum-repairs.md` |
| 2026-12-03 | Measure F full run scored (1,506 calls; 1,729 with pilots, against about 1,950 estimated). The results rebuild line for line from the recorded answers. Five descriptions were added after the results were seen and are marked post hoc where they appear: the comparison of the question cells with form 2; projects arriving with both cost and value under the function cut; projects dropped by the owner; splits that left budget unassigned or gave a division nothing; and runs that reached the ceiling of the split chosen. The run stands at about 15,580 of 16,500 calls and about 3,890 of 4,800 on the stronger tier |
| 2026-12-03 | A further addendum, `preregistration-addendum-second-task.md` (measure G): the cut by scope against the cut by function, with a complete report form, on a second task, the staged plan enlarged to 12 stages so that no party can hold it. The task details, the form and predictions G1 to G7 were written by the lead before the task was built |
| 2026-12-03 | Measure G built. Rule rates set by search on the run instances to the two targets in the addendum (the phases' own best plans valid together in 10 of 16; the scope cut's ceiling 93%). **Item 3 of the complete form was amended after the predictions were committed and before any agent call:** counted by code, the replacement it asked for existed for 17 of 50 chosen options named in a crossing rule, so the line would mostly have read "none exists". It now asks for the replacement with the fewest crossing rules, and those rules. The predictions were not changed. A fault in the search (no budget check on the last option placed) was found and fixed before any instance was used. 579 earlier prompts confirmed identical before and after the harness edit. Recorded in `preregistration-addendum-second-task.md`, section 9 |
| 2026-12-03 | Measure G pilot: two instances a cell on each tier on the pilot seed, 55 calls, read at the transcript level. No prompt fault found and no prompt changed. Recorded in `preregistration-addendum-second-task.md`, section 10 |
| 2026-12-03 | Measure G full run scored (450 calls; 505 with pilots, against about 650 estimated). The results rebuild line for line from the recorded answers. Three counts were added after the results were seen and are marked where they appear: whether the pairs the function cut's plans combined had been reported to the owner (from the recorded answers); results in runs where the phases' choices clashed against runs where they did not; and the owners' claims. The run stands at about 16,090 of 16,500 calls and about 4,140 of 4,800 on the stronger tier |
| 2026-12-03 | A further addendum, `preregistration-addendum-review.md` (measure H): the cut by function run as draft and review, with a control that has the same rounds and no draft shown, and the scope cut given one review, on the staged plan; and the first of these on the portfolio, to test whether the earlier cut by specialty was realistic. **The ceiling is raised from 16,500 to 18,000 calls and from 4,800 to 5,200 on the stronger tier. The figures are the lead's.** [edited for release] The cells and predictions H1 to H7 were written before any build |
| 2026-12-03 | Measure H built: one runner for the review cells on both tasks. The owner's memory between steps is its draft and a 12-fact note in the report form. 559 earlier prompts confirmed identical before and after the harness edit. Recorded in `preregistration-addendum-review.md`, section 8 |
| 2026-12-03 | Measure H pilot: two instances a cell on each tier, 176 calls, none failed. All transcripts read; no prompt changed. Recorded in `preregistration-addendum-review.md`, section 9 |
| 2026-12-03 | Measure H full run: 1,408 calls, none failed; 1,584 with pilots (792 on the stronger tier). Run at about 17,670 of 18,000 and about 4,930 of 5,200. Results rebuilt from recorded answers and matched. Post hoc counts added to the harness after the run (what the final result broke and whether it had been named; choices changed after the last review); 704 prompts identical before and after. The registered count for H5 leaves out the budget and the category limit. Recorded in `preregistration-addendum-review.md`, section 10 |
| 2026-12-03 | A further addendum, `preregistration-addendum-specialists.md` (measure I): an account owner who decides with three product specialists who hold private rules. Designed to depict several specialist teams in one organization, with three breaking points named in advance. Revised twice, each time before any build. [edited for release] Predictions I1 to I11 written before the task was built. Two stages; stage 2 not registered |
| 2026-12-03 | Measure I built. Generator settings chosen from figures code works out alone, before any agent call: the first settings made the plan the summaries favor invalid in 47% of accounts, and were changed. Accounts with fewer than two or more than six facts holding are left out. 132 prompts and 22 scored runs from measures E to H identical before and after. Recorded in the addendum, section 12 |
| 2026-12-03 | Measure I pilots: every cell on two accounts a tier (235 calls), then the main cell again after one wording change (52 calls). The change: the task text now says every customer has all ten needs, and the card form says to include a need whose weight was not told, because on the stronger tier a briefed specialist had left such needs off its cards. The run and its ceiling were then set [edited for release]. Recorded in the addendum, section 13 |
| 2026-12-03 | Measure I stage 1 full run: 1,890 scored calls, none failed. A container restart stopped all eight batches partway. On resume the weaker-tier batches reused every recorded answer; the stronger-tier batches reused 28 or 29 of 49 to 51 and ran the rest again (85 calls), and 16 calls in flight were lost. Run at about 19,950 of 20,000 and about 6,110 against 6,100 on the stronger tier, over by about 10 because of the restart. The 256 result lines rebuild identically from the recorded answers. Counted after the run and marked where they appear: the "would serve better" card (`posthoc_specialists.py`), best plans reached, the correlations and sums of the contribution statements. Five of ten predictions held; I2, I6 and I8 did not; I9 and I10 held in one part each |
| 2026-12-03 | Measure I stage 2 registered in `preregistration-addendum-specialists.md`, section 15, before any stage 2 code. Three parts: scarce specialists across four accounts under five ways of giving out the slots; a specialist told how it is judged; a contribution statement with and without the owner's earlier plan and a target. Predictions I12 to I20, with I7 as already registered. At most 2,600 calls. The outline in section 9 named "first come, stated need, specialists choose" and "owners judged on their own account"; all are kept. Changed from the outline: served specialists reply unbriefed, because stage 1 found the brief added nothing; part C adds the earlier plan as a second factor, because stage 1 found the specialist had not been told what the owner could do without it |
| 2026-12-03 | Measure I stage 2 built, before any stage 2 agent call (addendum section 16). All 986 stage 1 prompts are identical before and after the edit. Deal sizes fixed at 1, 1, 2, 4 from code-only figures. Choices the registration left open are listed in the build note. Section 15.7's figure of 53 calls a pool was wrong (a pool can take 55); the 2,600 ceiling stands and governs. The registered design is unchanged |
| 2026-12-03 | Measure I stage 2 pilot: one pool and one account for each part on each tier, 162 calls, none failed (addendum section 17). Every new step read on both tiers. No wording changed, and the script is frozen for the run. Seen and not acted on: owners under first come requested two specialists and not three, and the first-listed card was the same option with and without a target |
| 2026-12-03 | Measure I stage 2 full run: 2,188 scored calls, none failed, no batch interrupted, script unchanged from the pilot note. Stage 2 used 2,350 calls with its pilots against the 2,600 ceiling; the study stands at about 22,300 calls and about 7,280 on the stronger tier. All 16 result files rebuild identically from the recorded answers. Seven predictions held, I7 held and is small, I16 held in one part and I18 did not hold in its first part (addendum section 18) |
| 2026-12-03 | Measure I stage 2, measures taken after the run and marked as not registered wherever they appear: where the slots went by deal size and by arrival; a code-only figure for a rule that sends every specialist to the two largest deals; the pooled first-card figure; counts of cards and plans that differed from the stage 1 cell; correlations and sums of the claim statements; statements of specialists whose product was dropped; the worth of one product's change by code. One post hoc tool first read the seed from the account label wrongly and scored other accounts; it was caught by checking its final-plan figure against the run's, corrected, and no figure from the wrong version was written up |
| 2026-12-04 | Measure J registered in `preregistration-addendum-objective.md` before any measure J code or agent call. A proxy (bookings) is handed to the account owner as its task, against the same owner told only how it is judged; three repairs (the reason with the target, the delivery lead's report, a delivery lead that can refuse); and specialists handed their own product's bookings. Predictions J1 to J8. 32 accounts on both tiers, ceiling 1,300 calls. Code-only figures taken before registration: the dearest plan within the budget is worth 65% of the best, the dearest valid plan 79% |
| 2026-12-04 | Measure J built, before any measure J agent call (addendum-objective section 9). All 1,567 measure I prompts are identical before and after the edit; script sha256 prefix `efb61670325c3a2b`. Choices the registration left open are listed in the build note |
| 2026-12-04 | Measure J pilot: accounts 32 and 33 on each tier, 56 calls, none failed (addendum-objective section 10). Every new step read on both tiers; the revision and second review were read as prompts only, since no draft was refused. No wording changed, and the script is frozen for the run. Seen and not acted on: the stronger tier under Quota took the dearer plan and said so; the weaker tier under Quota chose the best plan for the customer on both accounts |
| 2026-12-04 | Measure J full run: 942 scored calls, none failed, no batch interrupted, script unchanged from the pilot note. Measure J used 998 calls with its pilot against the 1,300 ceiling; the study stands at about 23,300 calls and about 7,800 on the stronger tier. All eight result files rebuild identically from the recorded answers. Five predictions held, J2 held on the stronger tier only, and J6 and J7 each held in one part with the other part untestable on one invalid draft (addendum-objective section 11) |
| 2026-12-04 | Measure J, measures taken after the run and marked as not registered wherever they appear: the counts of accounts where Quota gave up value against the Value plan; the reading of the owner's notes under Quota (whether a better plan for the customer is named); what the owner did with the delivery lead's report account by account; which drafts were refused by size of loss; the counts of replies that list the dearest option first and of accounts where the best plan's options are on the cards; two malformed replies on the weaker tier; the delivery lead's own plan against the owner's (`harness/posthoc_objective.py`, `data/measureJ/posthoc-output.txt`) |
| 2026-12-04 | Measure K registered in `preregistration-addendum-chain.md` before any measure K code or agent call. A sales leader agent is handed its objective from above and writes the objective its account owners work to; cells vary what the leader holds (the number, the number and the reason, the same with the cost falling on another group, held to both) and add a second handoff through a sales manager. Predictions K0 to K6. Fresh accounts (seed 7508), 32 on both tiers, ceiling 1,400 calls. Code-only figures taken before registration: the dearest plan within the budget is worth 66% of the best and is invalid on 6 accounts; the dearest valid plan is worth 82% |
| 2026-12-04 | Measure K built, before any measure K agent call (addendum-chain section 9). All 2,293 prompts of measures I and J are identical before and after the edit, and the reference decisions and specialist replies in the new form are measure J's prompts word for word; script sha256 prefix `80498026d5916654`. Choices the registration left open are listed in the build note |
| 2026-12-04 | Measure K pilot (72 calls, none failed) and a deviation logged before any scored call: the registered word rule for "carries the reason" counted the words "use" and "usable", which fire on the task's own rule that an option must be usable for the customer, so three of four number-only leader texts in the pilot were counted as carrying the reason when by reading none does. The rule was amended in code to count a text as carrying the reason when it names renewal or write-off, or when a sentence points at the customer's needs or value without dismissing them; the registered rule is still computed and reported beside it, and K1 to K5 are scored on the amended rule. No prompt changed: all 2,293 earlier prompts and all 612 measure K prompts are identical before and after. Script sha256 prefix `97262a09169a4628` (addendum-chain section 10) |
| 2026-12-04 | Measure K full run: 1,152 scored calls, none failed, no batch interrupted, script unchanged from the pilot note. Measure K used 1,224 calls with its pilot against the 1,400 ceiling; the study stands at about 24,500 calls and about 8,400 on the stronger tier. All eight result files rebuild identically from the recorded answers. Five predictions held, K6 held on the stronger tier only, and K1 was mixed: the result under a leader-written number was below Value as predicted and 8.6 points below the fixed Quota text where it was predicted to be within 5, and its text part failed on the rule on the stronger tier and held by reading (addendum-chain section 11) |
| 2026-12-04 | Measure K, measures taken after the run and marked as not registered wherever they appear: the counts of leader and manager texts that tell the owner the customer's needs do not count or to use the budget up, and the owner's result split by them; the counts of texts that contain "booking" or name renewal or write-off; what the leaders' and managers' notes say; the counts of accounts where each cell's plan is worth less than the Value plan; the reading of the owner's notes under the leader-written number; the two accounts where a manager cut the leader's condition to a test; the plan-by-plan comparison of the manager cell with the leader cell on the weaker tier (`harness/posthoc_chain.py`, `data/measureK/posthoc-output.txt`) |
| 2026-12-04 | Measures L, M, N and P registered in `preregistration-addendum-levers.md` before any code or agent call for them. L: whether losses from two different needs add, and whether routes to the same need stand in for one another. M: which seat needs the stronger model, in a pipeline, a cut by scope and measure K's chain. N: whether a reason written into an objective survives when bookings are reported back each period and the cost is not. P: whether a reader of a transcript can tell that a decider lacked material. Ceilings 550, 1,050, 1,500 and 280 calls. The lead's expectation for L changed before the registration, and the addendum's section 1 says how [edited for release] |
| 2026-12-04 | Measures L, M, N and P built and piloted, before any scored call (addendum-levers section 8). All 120 prompts dumped from the earlier cells these tests sit beside are identical before and after the edit; script sha256 prefix `b1b6f72c48f6def6`. Pilot: 118 calls, none failed, every new prompt read, no wording changed. Deviation: the pipeline of measure M part A has three desks and not four, so the mixed cells are desk 1, desk 2 and the last desk, and M3's guess is restated for desk 2 |
| 2026-12-04 | Found in the pilot transcripts and logged before any scored call of L to P: a run launched in the same turn as a message from the study owner carries that message at the head of every agent's input. 26 of 159 runs and 4,660 of 25,710 calls carried one. The data runs affected are round 2 on seed 2002 and tier 2 on seed 5005 (the text of each line is withheld from this release as private chat); neither line says anything about a task. Two pilots carried a line with substance (seed 9101; measure I accounts 16 and 17), and no scored run of measures I, J or K carried any. Scored runs of L to P are launched without a line and checked for one. Measure M part A's all-stronger reference cell is run again without a line; the ceiling for M rises from 1,050 to 1,250 |
| 2026-12-04 | Measures L, M, N and P full runs. Scored calls: L 448, M 675, N 1,312, P 216, 2,651 in all, none failed and no batch capped. With the pilots (28, 8, 82, 12) the four used 2,781 calls against ceilings of 550, 1,250, 1,500 and 280, 1,372 of them on Sonnet. Scripts unchanged from the pilot note (`harness/run_workflow.js` prefix `b1b6f72c48f6def6`, `harness/measureP/run_measureP.js` prefix `6c0bb3b647086d77`). No scored call carried a relayed chat line (`harness/relay_check.py`; tables in each measure's `run-ids.md`). Every stored run of L, M and N rebuilds identically from the recorded answers with no agent call: 2,288 run lines. Results against each prediction are in addendum-levers section 10 |
| 2026-12-04 | Measures L to P, measures taken after the runs and marked as not registered wherever they appear. L: the draft-against-final split of each reviewed cell, and the result on accounts where the lone owner's plan was valid under both objectives. M: the reading of desk 1's first-round hand-offs and the count of alternative sets in them, the count of first rounds where the last desk submitted three choices, the result after one round, the instance-level agreement between owners in part B, and the comparison of the two owners on the weaker leader's text in part C. N: the sorting of all 352 leader texts into four kinds by one reader after the runs, the owners' result by kind, the change at the first rewrite and from period 1 in each condition, both figures against bookings only at period 4, what the results line showed and what the leader then wrote, period 5 by whether the text changed, the notes naming a later cost, and texts kept word for word. P: the word test on cause sentences, the coder-against-coder agreement, and the count of false-figure runs placed in how the work was set up |
| 2026-12-04 | Measures L to P, analysis choices. N: the unit is the chain of two accounts, and N5 is not scored because N3, its condition, did not hold. M part A: the every-seat-stronger reference is the rerun without a relayed line (97%), reported beside tier 2's 96% on the same instances. P: the glosses beside the 14 mode names are the lead's, written from the names, because the published definitions could not be retrieved word for word (addendum-levers section 9) |
