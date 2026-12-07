# Limits

Read this before citing any figure from study 1.

Study 1 is an exploratory study. It was registered before each test and its failed predictions are kept, but most of its tests were run once, and an independent methods review found problems that limit what it can show. This file lists them. `CLAIMS.md` says, claim by claim, which results hold up under a stricter analysis.

## Who did the work

An AI assistant (Claude, running in Claude Code, called "the lead" in the files) wrote the hypotheses, the task generators, the prompts, the scorer, the analysis scripts and the report, under the direction of the study's owner, who approved each test before it ran. Several preregistration addenda say that their predictions were written by the lead and not reviewed by the owner. Every model involved in the study came from one developer, Anthropic: the lead, the agents being tested, and the agents that coded transcripts in the review test.

## How the agents were run

- Each agent call ran as a subagent of the coding assistant, with that tool's "Explore" agent type. Each call therefore also received the tool's system prompt, a listing of the session's skills and connectors, and the session's environment details, none of which the study wrote. The task text told the agent that everything it needed was in the message and not to use tools. In the case-audit test (excluded from this repository) agents did read files, as instructed.
- In 4,660 of 25,710 calls made through 2026-12-04, the launching tool placed a line from the owner's chat at the head of the agent's input. The report's section 9 describes the check made on it. Those lines are not published; each affected record carries `relayed_request: true`.
- The models were requested as "haiku" and "sonnet" with effort "low". The transcripts record the served models: `claude-haiku-5-5` and `claude-sonnet-5-5` (and `claude-opus-5-5` for the excluded case audit). Temperature and random seed were not set. Answers came back through a forced structured-output tool call.
- Each condition used one wording of its prompt. A different wording could give a different result.

`runner/run_api.mjs` reruns the same scripts against the public API with the served models pinned and no system prompt. Its results will not be identical to the originals, because the context differs and sampling is not seeded.

## Statistics

- **Replication.** The preregistration's main protection against chance findings was a rule that nothing is relied on without a rerun on fresh instances. That rule was applied to rounds 1 and 2 only. Most of sections 2.6 to 2.18 are single runs. Where reruns exist, several effects shrank (the report's pooled figure for "different readings of the goal" hides a fall from 19 to 5 to 0 points across rounds). Study 2 (`study2/`) later reran four of the essay's results on fresh instances with two draws each, under a registration made before it ran: three repeated at close to their study 1 size, and one (the sales number without its reason) repeated in direction at about a fifth of its study 1 size. The other single-run results remain unreplicated.
- **Independence.** Each cell is 16 generated instances with one draw per instance. Instances are reused across cells, levels and both models. Counts such as "64 of 64" rest on 16 to 32 instances, and some reported intervals pool both models or both levels as if they were independent.
- **Intervals.** The report's intervals are percentile bootstraps over 16 instances, which run too narrow for outcomes this close to all-or-nothing. No correction was made for the number of comparisons.
- **Discovery and testing on the same instances.** Some repairs were designed after a failure was seen and then tested on the same instances, against controls from an earlier run rather than run at the same time.
- **Readings after the run.** Several results come from the lead reading agents' texts after the run, without blinding: the coding of leaders' texts in 2.17, some counts in 2.7 and 2.14, and the first-seat figures in 2.16.

## What the tasks measure

- The tasks are synthetic planning problems the lead built, graded against an optimum the lead's code computes. "Worse for the customer" means a lower score on the lead's weighting of the customer's needs.
- In the sales-target test (2.13, 2.14), the objective prompt says "A higher total is better". An agent that maximizes price is following that instruction correctly. The "reason" paragraph tells the agent that options the customer cannot use are written off, which changes the objective as well as explaining it. The test shows what happens when a correctly stated objective is replaced by a narrower one; it does not show agents behaving like people under pressure.
- Every prompt opens "You are one participant in a work simulation", and both models are trained to decline deception. Agents declining to mislead (2.4) says more about that training than about the absence of a personal stake.
- The names the report gives results (Process Friction, Strategic Disconnection, Momentum Mirage and the rest) are the owner's diagnostic categories. Each test made a breakpoint concrete as one prompt condition chosen by the lead. The mapping is an interpretation, not a measurement.

## The review test (2.18)

The definition given to the coding agents for the published category "loss of conversation history" was "loses or ignores earlier content that was in its own context". Material that was never sent cannot meet that definition, so the result that no coder chose it was built into the test. The published category closest to the cause, "information withholding", was chosen as primary in 6 of the 32 codings of runs where material went missing. The coders were the same two model families as the agents, not people, and their agreement on the origin of a failure was only fair (Cohen's kappa 0.34, 95% interval 0.22 to 0.46). The independent unit is the run: the "24 of 32" and "0 of 64" counts rest on 16 runs.

## Not tested

Teams of people, teams that mix people and agents, models from other developers, other task families, and real work.
