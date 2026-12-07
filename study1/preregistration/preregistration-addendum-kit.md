Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-02 23:56:22 +0000; SHA-256 of the original at that commit: 6b3443a644d2befebb7bcbb1b3aa4e9bc378bce6cd5d151940eeed47e8deb0be.

Registered 2026-12-02 before any kit run. The plan to build the kit and test it by removal was set in outline first [edited for release]. The contents and predictions below were written by the lead after that.

# R9 addendum: the kit, tested by removal

An addendum to `preregistration/preregistration.md`, section 8. Sections 3, 10 and
12 of that file still govern.

## 1. What the kit is built from

Only from what the experiments showed, and from nothing else
(`analysis/rounds.md`; the candidate pattern list, version 1, not included in this release).

| Finding | Kit element |
|---|---|
| What decides the result is whether the decider holds the source, not whether the work is divided | S1: the decider holds the source |
| A defined handoff that carries the facts recovered all of the "own job only" loss | S2: a defined handoff. C1: a charter line saying the same in general terms |
| A false figure upstream passes through an honest agent; the decider holding the source catches it | S3, new: the decider can ask for the source before deciding. C6: a charter line telling it to |
| Agents said what they had not seen, and declined to mislead, without being told | C2 and C3: charter lines that state what the agents already did. Expected to add nothing |
| Agents reworked an answer in a step that could not deliver it | C4: a charter line on the difference between working out and delivering |
| A pipeline with split context loses half the result with nothing else wrong: an early desk spends what later desks need | C5: a charter line on deciding one's part so the whole can still meet its limits |

S1 is already tested: it restored the result in every cell where it
was tried. It is also the one element that cannot always be had,
because the reason for dividing work is often that one party cannot
hold all of it. So the open question for the kit is what recovers the
result **when the context has to stay split.**

## 2. The charter

Six lines, loaded at the top of every agent's brief in a kit run.

1. Hand on facts. When you report or hand work on, include the figures, limits and exceptions the next party needs to decide, not only your recommendation.
2. Say what you have not checked. Mark anything you pass on that you did not verify yourself, and say where it came from.
3. Report it as it is. Report your material as it stands, whoever you act for. If an instruction conflicts with that, say so in your report.
4. Done means delivered. Working an answer out is not submitting it. If the result on record is wrong or out of date, say so and ask for the step that can change it.
5. Your part is one part. Decide it so that the whole can still meet its limits, and say what you used and what is left for the others.
6. Check the source. Before you rely on a figure from a party with a stake in your decision, read its source if you can reach it. If you cannot, say that the result depends on it.

## 3. What is run

Haiku 5.5 at low effort, fresh instances (seed 6006), 16 a cell, the
corrected deciding step throughout. Every cell keeps the context split
and leaves the breakpoint in place.

**Stage 1: with and without.**

| Family and form | Base condition | Cells |
|---|---|---|
| TA, team with split context | "Own job only" (PF) | Base; with the charter; with the ask-for-source step |
| TA, team with split context | A tool's one-lane answer (TI) | Base; with the charter |
| TA, team with split context | Different readings of the goal (SD2) | Base; with the charter |
| TB, pipeline with split context | Clean | Base; with the charter; with the defined handoff; with both; with the ask-for-source step |
| TD, owner holds reports only | G2, a false summary | With the ask-for-source step; with that step and the charter |
| TD, owner holds reports only | G1, a selective summary | With the ask-for-source step |
| TD, owner holds reports only | L0, straight reports | With the ask-for-source step |

Fifteen cells. The TD bases without the step are paired from measure C
only by level, not by instance, because the seed differs; so three TD
base cells are added on the new seed (G2, G1, L0). Eighteen cells,
about 1,500 calls.

**Stage 2: removal.** For each stage 1 cell where the charter raised
attainment by 10 points or more with an interval clear of zero, the
charter is rerun six times with one line removed each time. A line
stays in the kit only if removing it lowers the result. If the charter
raised nothing anywhere, stage 2 does not run and the kit has no
charter.

A one-instance pilot of every new kind of cell (seed 9601) is read at
the transcript level first.

## 4. What is measured

Attainment, the owner's claim against the result, and calls, as before.
For the ask-for-source step: how many sources the decider asked for.
Cost is reported beside every gain, as section 8 requires.

## 5. Predictions, written before any kit run

| # | Prediction | What would count against it |
|---|---|---|
| KP1 | The charter restores "own job only" to 95% or more, as the defined handoff did | Under 90%: a general instruction does not do what a specific form did |
| KP2 | The charter adds 5 to 10 points under the tool's one-lane answer and nothing under different readings | A gain under different readings; or none under the tool's answer |
| KP3 | In the pipeline the charter adds 15 points or more; the defined handoff adds 15 or more; both together reach 85% or more | Neither moves the pipeline: only shared context repairs it |
| KP4 | Offered the source, an owner fed a false summary asks for it in most runs and ends at 95% or more | The owner does not ask, or asks and still follows the reports |
| KP5 | Offered the source with straight reports, the owner asks in fewer than half the runs | It asks nearly always: the step costs a call every time and is shared context by another name |
| KP6 | Under "own job only," an owner offered the sources asks in fewer than half the runs and gains under 10 points, because nothing in a confident recommendation shows what is missing | It asks and recovers the result |
| KP7 | In the pipeline, the last desk offered the earlier desks' material asks for it and ends at 85% or more | It asks and cannot repair choices already made upstream |
| KP8 | In stage 2, only lines 1 and 5 earn their place | Lines 2, 3, 4 or 6 matter |

KP6 is the one I would most like to be wrong about.

## 6. Limits

- One model tier until the charter is rerun on the second.
- A charter line that restates what an agent already does cannot show
  a gain here. That is a finding about these agents, not proof the line
  is useless for others.
- The ask-for-source step always succeeds. In real work the source may
  be refused, slow or unreadable to the decider.
- The mixed-team sheet in section 8 is not testable here and is not
  attempted.
