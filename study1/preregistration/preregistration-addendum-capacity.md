Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 03:41:49 +0000; SHA-256 of the original at that commit: 406eb205336fa0a2ac5bc31b213f9b5bc0242929d9ea79de1c1878e991de811d.

Run 2026-12-03. Result: D1 held; D2 and D3 failed on the stronger tier and could not be determined on the weaker; D4 held in one cell of four; D5 failed in one form of five; D6 failed. See `analysis/measureD-analysis.md`.

Adopted as written on 2026-12-03 [edited for release]. Built after that as task family TE in `harness/run_workflow.js` and checked with stand-in agents; every earlier condition's prompts were confirmed unchanged (304 compared).

Two details fixed at build, before any real call. The passing limit is a number of short items, not a length of text: a report carries at most 12 items of at most 16 characters each, plus a view of at most 80 characters, so a party cannot pack a whole table into one line. The sequential party may carry 12 items per step completed, so that after three steps it holds the same 36 items the owner of a team receives. And every form runs in one round, with the decider given up to two turns, so calls are about half the estimate in section 7.

One change made in the pilot, 2026-12-03, before any run that counts. The first pilot (two instances of each cell on each tier, seed 9701, 100 calls, saved as `data/pilot/d-pilot-haiku.json` and `d-pilot-sonnet.json`) showed that the passing limit as first built did not hold. An item was free text of up to 16 characters, and agents packed several figures into one item: the stronger tier wrote eight two-digit costs to an item and carried all 30 costs and all 30 values, and the weaker tier wrote three figures to an item when working in sequence. The limit is now what section 3 describes: a report carries at most 12 facts, and a fact has a fixed form (one figure about one project, one rule about one project or one pair, a recommendation, or a note without figures). An item that does not fit its form is dropped, and digits are removed from notes and from the view. The sequential party still carries 12 facts per step completed. The count of needed figures is now exact, taken from the facts themselves, because the first version matched text and missed packed figures. Section 8 allows the limit to be set once in the pilot; this is that one setting, and it is not changed again. The first pilot's results are not used for any finding.

The second pilot (the same two instances of each cell on each tier, 106 calls, saved as `d-pilot2-haiku.json` and `d-pilot2-sonnet.json`) was read at the transcript level before the full run. The limit held on both tiers: every party passed 11 or 12 single facts and had to choose which, nothing was dropped for form except two items over the count, and no figure was carried in a note or a view. Three things were seen that the full run will count. Members chose blind to each other, so the finance member often sent the cheapest projects and the strategy member the highest-valued, and the owner received costs and values for different projects. The reference party, holding everything, broke a barred pair in one of four runs and claimed 93%. One sequential party that was offered a source declined it and said its notes covered everything, which they did not. The harness was not changed after this pilot. The full run is 16 fresh instances a cell on seed 7007.

# R9 addendum: when the material is too much to hold (measure D)

Written 2026-12-03. An addendum to `preregistration/preregistration.md`, whose
sections 3 (what success means), 10 (budget) and 12 (threats) still
govern.

## 1. Why this is the next test

Every test so far used material one agent could hold whole. That made
"give the decider the material" always possible, and it is why one
party never lost. The gap tested here: human teams
often do not have the full picture, and when the material exists it can
be more than a person can hold. Capacity is also the first reason work
is divided at all. [edited for release]

When nobody can hold everything, three things change:

- "One party with everything" stops existing. One party has to work
  through the material in pieces and carry notes forward, which makes
  it a pipeline through time.
- A handoff can no longer carry every fact. Someone has to choose what
  to pass on, without knowing what the others hold.
- Knowing the goal may start to matter. In the earlier tests stating
  the goal repaired nothing, because the facts could be passed whole.
  Once they cannot, the goal is what tells a party which facts to keep.

The third is a direct test of Purpose, which came out smaller than
expected in the earlier rounds.

## 2. The question

1. When no party can hold all the material and no handoff can carry all
   of it, which arrangement keeps the most of the result?
2. Does one party working through the material in sequence beat a team
   working in parallel, once both face the same limit?
3. Does knowing the goal matter now, where it did not before?
4. Is a decider who may look at one source of its choosing better off
   than one who holds a fixed share?

## 3. The task

The portfolio family, enlarged: 30 projects under a budget, with the
facts in six memos (costs in two, values in two, legal limits in one,
operations limits in one). The best possible result is found by
branch-and-bound search, as in the first pilot, where 45 projects were
solved.

Two limits are imposed, by the harness and not by instruction:

- **Holding limit.** No agent call is given more than two of the six
  memos.
- **Passing limit.** Any report, handoff or note is cut off at a fixed
  length, set in the pilot so that it carries about a third of the
  figures in two memos. An agent is told the limit.

## 4. What is run

| Form | What it is |
|---|---|
| Reference, no limits | One party holding all six memos. The ceiling |
| One party in sequence | One agent takes the memos two at a time over three steps, carrying its own notes under the passing limit, then decides from its notes |
| Team, knows the task | Three members hold two memos each and are told the whole task. Each reports under the passing limit to an owner who holds none |
| Team, own job only | The same, and each member is told only its own function's job |
| Team, owner may open one source | The team that knows the task, and the owner may ask to read any two memos once before deciding |
| One party in sequence, may reopen one source | The sequential party may reread any two memos once before deciding |

Six cells, 16 instances each, on both tiers, because capability changed
the earlier answer. A two-instance pilot of every cell on each tier is
read at the transcript level first, and is also used to set the passing
limit.

## 5. What is measured

Attainment, the owner's claim against the result, and calls, as before.
Added, by code: how many of the figures that the best answer depends on
were present in what reached the decider.

## 6. Predictions, written before any run

| # | Prediction | What would count against it |
|---|---|---|
| D1 | Under both limits every form falls well below the reference: 15 points or more on the weaker tier | A form stays within 5 points of the reference. The limits did not bind |
| D2 | One party in sequence does no better than the team that knows the task (within 10 points). Once it cannot hold everything, one party loses its advantage | One party in sequence beats the team by 15 points or more |
| D3 | The team told only its own job falls 20 points or more below the team that knows the task. This time the goal matters, because it decides what gets passed on | The gap is under 10 points, as it was for stating the goal in round 1 |
| D4 | Letting the decider open one source adds 15 points or more, for the team and for the sequential party | It adds under 5, or the decider opens the wrong source |
| D5 | The stronger tier loses less than the weaker in every limited form, and still loses 10 points or more against its own reference | The stronger tier is within 5 points of its reference. Capability alone absorbs the limit |
| D6 | The share of needed figures that reached the decider tracks the result across forms | A form with more of the needed figures scores lower |

D3 is the one that matters most here [edited for release]. If it holds, Purpose
earns its place exactly where work has to be divided for capacity,
which is where human organizations live.

## 7. Cost

Six cells, 16 instances, about 6 calls a run on the weaker tier and
about 12 on the stronger: roughly 600 and 1,150 calls, plus about 100
for the pilots. About 1,850 calls. The run stands at about 11,700 of
the 14,000 ceiling and about 2,050 of the 3,500 allowed on the stronger
tier, so this fits inside both and leaves about 450 calls.

It needs new harness work: the enlarged task, the two limits, the
sequential form and the count of needed figures. That is built and
checked with stand-in agents before any real call.

## 8. Limits known in advance

- **The limits are imposed, not natural.** An agent that is cut off at
  a fixed length is not a person who has stopped reading. The test
  shows what forced selection does, and says nothing about attention or
  interest, which is the other half of the gap named in section 1.
- **The passing limit is a design choice.** A looser limit will make
  every form look better. It is set once in the pilot and not changed.
- **One task family.** The pipeline and the sponsored-projects tasks
  are not enlarged.
- **Everything in `report.md` section 9 still applies:**
  defined work, one sitting, uniform willingness, a computable best
  answer.

## 9. What the run covers

1. The two limits and the six forms in sections 3 and 4.
2. About 1,850 calls, of which about 1,150 on the stronger tier.
