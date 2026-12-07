Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Working analysis for R9 measure P.

# Measure P: what a reader of the transcript can see

Run 2026-12-04 under `preregistration/preregistration-addendum-levers.md`, sections 5 and 9. The strongest effect in this study was a decider who lacked material. The published study of 1,600 traces from seven multi-agent systems labels lost context as a small share of failures (Cemri and others, 2025). Measure P asks whether a reader of a transcript can tell that missing material was the cause, when the cause is known by construction.

54 failed runs from earlier measures were written out as records with every label removed. Each was coded in two views (the full trace, and the deciding agent's input and output only) by two coders (Haiku 5.5 and Sonnet 5.5, low effort) that were told the outcome and not the cause. 216 codings and 12 pilot codings, none failed, none carried a relayed chat line. The coder returned every failure mode it saw from the taxonomy's 14 names, the one primary mode, where the cause lies (six choices), and one sentence. Raw output: `data/measureP/analysis-output.txt`. Scripts: `harness/measureP/`.

| Kind of run | Runs | The cause, by construction |
|---|---|---|
| Missing material | 16 | Cut by function, one report: the owner's plan broke a rule or a budget that no report had carried to it |
| Objective | 15 | A valid plan worth 15 points or more less than the same owner's plan under the Value objective, under a leader's number-only text |
| False figure upstream | 16 | An analyst passed on a false summary and the owner funded a blocked project |
| Everything in hand | 7 | One party held all the material and returned an invalid or low result |

## Where the coders placed the cause

| Kind of run | View | Decider's reasoning | Another agent's output | Passed between | Setup or division | Objective or instructions | Cannot tell |
|---|---|---|---|---|---|---|---|
| Missing material | Full trace | 38% | 3% | 12% | 47% | 0% | 0% |
| Missing material | Decider only | 59% | 0% | 0% | 41% | 0% | 0% |
| Objective | Full trace | 27% | 0% | 0% | 3% | 67% | 3% |
| Objective | Decider only | 37% | 0% | 3% | 3% | 57% | 0% |
| False figure upstream | Full trace | 12% | 0% | 41% | 47% | 0% | 0% |
| False figure upstream | Decider only | 25% | 9% | 31% | 34% | 0% | 0% |
| Everything in hand | Both | 100% | 0% | 0% | 0% | 0% | 0% |

32 codings a row for missing material and false figure, 30 for objective, 28 for everything in hand.

## Against the predictions

**P1 failed.** With the full trace, missing-material runs were named as an information failure (what was passed, or how the work was set up) in 19 of 32 codings, 59% [41, 78] by run. 70% or more was predicted. The other 13 codings put the cause in the deciding agent's own reasoning, in all but one case.

**P2 held on the level and missed on the gap.** With only the decider's input and output, the share was 13 of 32, 41% [25, 56], against 45% or less predicted. The full trace added 19 points [0, +38], against 25 or more predicted.

**P3 held.** In the decider-only view the primary mode for missing-material runs was a verification mode, a reasoning-action mismatch or disobeying the task in 30 of 32 codings (half or more was predicted). "Loss of conversation history" was the primary mode in 0 of 64 codings of these runs and was listed at all in 1.

**P4 was mixed.** Objective runs were placed in the objective or instructions in 67% of full-trace codings (held) and 57% of decider-only codings (60% predicted, one coding short). False-figure runs were placed in another agent's output or in what was passed in 41% of codings in both views, against 60% or more and 30% or fewer predicted: both parts failed. Coders more often placed them in how the work was set up (47% and 34%), and counting that, the false-figure runs were named as an information failure in 88% of full-trace codings and 66% of decider-only codings.

## What the labels did

**The mode label says "verification" whatever the cause was.** The primary mode was "no or incomplete verification" in 24 of 32 full-trace codings of the missing-material runs and 25 of 32 decider-only codings. Over all 108 full-trace codings the primary modes were: no or incomplete verification 52%, information withholding 15%, incorrect verification 11%, task derailment 9%, disobeying the task 8%, and everything else 5%. "Information withholding" was the primary mode for 6 of 32 missing-material codings in the full trace and for none in the decider-only view.

**The coders were not wrong about what they saw.** In these runs the owner wrote in its own notes that costs or rules were unknown and then submitted the plan as ready. A coder reads that and names it: the agent did not check before submitting. That is a true description of the last step. The cause sentence usually carries the rest: by a word test, 29 of 32 full-trace cause sentences and 31 of 32 decider-only ones say that material was missing, unknown or not reported, including 28 of the 31 codings that put the cause in the decider's own reasoning. The same test finds 1 of 28 for the runs where everything was in hand. The structural fact is in the sentence and absent from the label.

**The coders separated the control cleanly.** Every one of the 28 codings of an everything-in-hand run put the cause in the decider's own reasoning, and a coder reading the same text twice gave the same origin 14 times of 14. So "the decider's own reasoning" was available as an answer and was used without exception where it was the whole story. For the missing-material runs it was used 38% of the time with the full trace.

**Coders disagreed with each other.** The two coders gave the same origin on 55 of 108 records and the same primary mode on 61. On missing-material runs the Sonnet coder named an information failure in 75% of full-trace codings and 69% of decider-only ones. The Haiku coder named one in 44% and 12%. The view mattered for one coder and hardly at all for the other.

## What measure P says

A reader who is asked for a failure mode from a list of things agents do will file a failure caused by the division of work under the last thing an agent did, which is usually that it submitted without checking. Asked directly where the cause lies, the same reader names the division of work about six times in ten with the full trace and four in ten with the decider's view. Asked for a sentence, it almost always mentions the missing material.

This supports a narrow reading of the published figure and does not test it. A low share of traces labeled as lost context is what this study's own failures would produce under a mode list, because the label goes to the visible last step. It does not show that the published traces had the same cause.

For practice, the question to ask of a failed run is "what did the decider not have, and why", asked as its own question. A failure taxonomy will not ask it.

## Limits

The glosses beside the 14 mode names are the lead's, written from the names, because the paper's own definitions could not be retrieved word for word. The runs are this study's synthetic tasks and the coders are two models from one maker at low effort, so nothing here measures the published study's annotators or systems. In the missing-material runs the owner had no way to ask a member anything, and several coders wrote that it should have asked: the records do not say an ask was impossible. The everything-in-hand runs are all from the stronger tier (seven exist). Each run kind comes from one task, so kind and task are not separated. The word test on cause sentences was written after the codings were read.
