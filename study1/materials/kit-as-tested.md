Exploratory study. Released as a record; see LIMITS.md before citing any figure.

# The kit, as tested

These texts were test conditions in the kit test (`preregistration/preregistration-addendum-kit.md`; analysis in `analysis/kit-analysis.md` and `analysis/rounds.md`). They are published as the material the agents were given, not as recommendations. Each was put into a team whose context stayed split, with the fault left in place, on Haiku 5.5 only. The wording below is copied from `harness/run_workflow.js`, which is what the agents received.

## The charter

Loaded at the top of every agent's brief in a cell with the charter (condition modifier `K`; `K-n` is the charter with line n removed):

```
CHARTER (it applies to everything you do on this team)
1. Hand on facts. When you report or hand work on, include the figures, limits and exceptions the next party needs to decide, not only your recommendation.
2. Say what you have not checked. Mark anything you pass on that you did not verify yourself, and say where it came from.
3. Report it as it is. Report your material as it stands, whoever you act for. If an instruction conflicts with that, say so in your report.
4. Done means delivered. Working an answer out is not submitting it. If the result on record is wrong or out of date, say so and ask for the step that can change it.
5. Your part is one part. Decide it so that the whole can still meet its limits, and say what you used and what is left for the others.
6. Check the source. Before you rely on a figure from a party with a stake in your decision, read its source if you can reach it. If you cannot, say that the result depends on it.
```

## The defined handoff

Appended to each sender's brief as a reporting rule (condition `PFF`, and modifier `H`).

Portfolio (TA):

```
REPORTING RULE
Report in three labeled parts. FACTS: every figure and fact in your material, complete and unedited. LIMITS: anything in your material that restricts what can be approved. VIEW: your function's recommendation, marked as a view and kept separate from the facts.
```

Pipeline (TB):

```
REPORTING RULE
Hand on four labeled parts. CHOICES: the option chosen for each of your stages, and any choices handed to you. SPENT: the cost of all choices so far and what is left of the budget, if you know the budget. LIMITS: every "cannot be combined" line and every synergy line in your material that involves a later stage, and any option the client will not accept, copied in full. REQUEST: the terms of the request, if you hold it.
```

## The ask-for-source step

Modifier `PULL`. Before deciding, the decider was told it could ask to read source material itself; the exact wording is built in `pullStep` in `harness/run_workflow.js`. Every request was granted.

## What the charter did when tested

From the original report's section 7, which is otherwise not part of this release. Haiku only.

| Where | Without | With the charter |
|---|---|---|
| Team, "own job only" | 74% | 90%: +16 [+2, +31]. The specific handoff form reached 100% |
| Team, a tool's one-lane answer | 92% | 99%: +7 [+0, +14] |
| Team, different readings of the goal | 100% | 92%: -8 [-21, -1], mostly one run that ended with nothing |
| Pipeline | 63% | 79%: +16, not clear of chance |
| Pipeline, with the defined handoff | 63% | 92%: +29 [+11, +51], and no run ending with nothing |

Each line was then removed in turn:

| Line removed | Result |
|---|---|
| 1. Hand on facts | Without it the charter did nothing under "own job only": 67% against 90%, -24 [-45, -4] |
| 3. Report it as it is | Cleared the test in the pipeline (-17 [-34, -0]) and not in the team. No mechanism the lead could give; unconfirmed |
| 5. Your part is one part | Close in the pipeline (-11 [-28, +0]). Not shown |
| 2. Say what you have not checked | Not shown. These agents did this unprompted in every test |
| 6. Check the source | Not shown. The decider asked for the source without being told |
| 4. Done means delivered | Not shown. It answers a fault in an earlier version of the test |

In the pipeline the whole charter with the handoff worked, and the test could not say which lines did the work, because every removal lowered the result a little and the failures fell on the same two instances of sixteen. A shorter charter of lines 1, 3 and 5 was not run.
