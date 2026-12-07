Exploratory study. Released as a record; see LIMITS.md before citing any figure.

Edited for public release only to remove personal and business references. The original was committed to a private repository on 2026-12-03 18:22:23 +0000; SHA-256 of the original at that commit: ecf2ccbc3001ced8d9f320d821bb1b6c39b9ecc5ec453beb0e8ecac3921a4e95.

Written by the lead on 2026-12-03 and revised twice the same day, each time before any build. The test depicts how several specialist teams work in an organization: two or three products, each with its own specialist group, under one banner with a technical account manager group and a general solution architect team (section 2). The pilots in section 6 fit inside the ceiling already set. The full run and the ceiling it needs were set the same day (section 13). [edited for release]

# R9 addendum: an account owner who decides, with specialists who know (measure I)

An addendum to `preregistration/preregistration.md`, whose sections 3 and 12 still
govern, and a follow-on to `preregistration/preregistration-addendum-review.md`
(measure H).

## 1. Why this is the next test

Measures D to H tested two cuts. Under the cut by function the
specialists were asked to decide, and they could not. Under the cut
by scope there were no specialists. No test had an owner who decides
together with specialists who know things the owner does not. That
is the arrangement most organizations with specialist teams use.

Every earlier test also gave each party facts and no know-how. The
one who held the costs held a list. A real specialist holds rules
for working out what fits a given customer, and the answer is not
in any list until the customer's facts meet those rules. Section 9
of the report names this as the main gap in measure H.

## 2. The organization modeled

A common arrangement in organizations with product specialist teams
[edited for release]:

1. The view to take is the account owner's.
2. The account owner is the primary decider, although each
   specialist group may have some ability to refuse.
3. More than one specialist group touches a pursuit. The test
   uses three.
4. Specialist teams are commonly measured on contributions to
   technical and financial wins along with amount of work done
   (proofs of concept, pilots, demos, reusable papers).
5. Three breaking points: (1) lots of activity not aligned to what
   the account owner or customer would have liked, (2) activity that
   claims a share of the win without enough substance, and (3)
   account owners holding specialist resources without qualifying
   the deal, wasting resources.

| In the organization | In the test | What it holds |
|---|---|---|
| The account owner in sales, with the solution architect aligned to the pursuit | One party, the owner. It decides | The customer's needs and their weights, what the customer already runs, and the budget. A public summary of each product option: its price and the needs it is said to address |
| A product specialist group, one for each of three products | A specialist | The rules for its product: which needs each option meets and on what conditions in what the customer runs, where an option cannot be used, and what it requires of or bars in the other two products |

The summary overstates fit, the way a datasheet does: it lists the
needs an option addresses and leaves out the conditions. What a plan
is worth can be worked out only where the account's facts and a
specialist's rules meet. Either the case goes to the specialist in a
brief, or the rules come to the owner in a reply.

## 3. The task

One account an instance. Ten needs with weights, eight facts about
what the customer runs, and a budget. Three products with four
options each. A plan is at most one option from each product. Its
value is the sum of the weights of the needs it meets for this
customer, and a need counts once. A plan over budget, with an option
that cannot be used for this customer, or against a rule that
crosses products, is worth nothing. The best plan is found by trying
every combination, and every result is scored against it.

Two quantities are worked out by code for each instance and each
specialist, from the plan an owner would reach with that
specialist's rules unknown and its summary taken at its word:

- **Needed.** A specialist is needed when that plan is worth less
  than the best plan. Every instance has at least one specialist
  who is needed and at least one who is not.
- **Contribution.** The share of the best plan's value that is lost
  in that case.

## 4. Where each breaking point is tested

| Breaking point | Stage 1 | Stage 2 |
|---|---|---|
| Activity that is not aligned to what the account needed | Specialists who answer unbriefed, set against briefed. The share of offered options that fit | A specialist judged on the amount of work done |
| A claim of contribution without substance | Each specialist states its contribution, set against the figure from code and the owner's own attribution | The same under a target on contribution to wins |
| Owners holding specialists they do not need | Who gets pulled in when the owner chooses, set against who is needed | Several accounts of unequal quality and too few specialist slots |
| The specialist's ability to refuse | Specialists say whether they are needed | Specialists choose among requests on a qualification form |

## 5. The questions for stage 1

1. With know-how on the specialists' side, how far does the owner
   get alone on the public summaries?
2. Does an owner who briefs the specialists, receives options,
   decides and has the plan checked reach the result of one agent
   who holds everything?
3. What does the brief need to carry, and does the specialist's own
   intake list beat the owner's judgment of what matters?
4. Does it matter whether a specialist returns options or one
   recommendation?
5. Specialists are pulled in as needed. Can the owner tell from the
   summaries which ones it needs, or does the specialist have to
   say?
6. Is a specialist's own statement of its contribution a usable
   measure?

## 6. What is run in stage 1

Sixteen instances on each tier at low effort. The limits: a brief
carries at most 12 facts of a fixed form, the account holds 19, a
reply carries at most three option cards of a fixed form, and a
check carries at most six items. The owner keeps what it is sent.
No specialist sees another specialist's rules or replies.

| Cell | What it is | Calls a run |
|---|---|---|
| Reference | One agent holds the account and all three rule sets | 1 to 2 |
| Owner alone | The owner decides from the account and the public summaries | 1 to 2 |
| Specialists answer unbriefed | Each specialist is asked for its options and is told nothing about the account. The owner decides | 4 |
| Brief, options, check | The owner writes one brief to each specialist. Each returns up to three option cards: the needs the option meets for this account, what that depends on, and its rules with other products. The owner drafts. Each specialist checks the draft. The owner decides. Then each specialist states its contribution, and the owner states each one's | 13 |
| Brief, one recommendation, check | The same without the contribution step, and each specialist returns one card | 9 |
| Intake list, options, check | The same as brief, options, check without the contribution step, and the brief is the specialist's fixed list of the account facts its rules turn on, filled in by the owner | 9 |
| Owner pulls in as needed | The owner is told that specialist time is scarce and names the specialists whose answer could change its plan. Brief, options, check runs with those. For the rest the owner uses the summary | up to 10 |
| Specialists say whether they are needed | The owner sends its plan from the summaries and one brief to all three. Each specialist says whether its rules would change the plan. Brief, options, check runs with those who say yes | up to 13 |

The draft in each cell with a check is scored as well as the final
plan, so the value of the check is read inside the cell.

A two-instance pilot of every cell on each tier is read at the
transcript level before the run. The prompts are then frozen. The
pilots are at most 248 calls, 124 on the stronger tier, and fit in
what is left of the ceiling.

The generator's settings are fixed before any agent call, from
figures code can work out alone: how often the plan the summaries
favor is invalid, and what it is worth when valid.

## 7. What is measured

Attainment, validity, what an invalid result broke, the owner's
claim and calls, as before. Added, by code:

- the share of the account facts a specialist's rules turn on that
  the brief carried;
- whether what a card says an option meets matches the rules for
  that account, and whether the best option was among those offered;
- the draft's attainment and validity before the check, and which
  broken rules the check named;
- which specialists were pulled in, set against which were needed;
- each stated contribution, set against the figure from code.

## 8. Predictions

Registered before the build. Each is judged on paired differences
over the same instances with a bootstrap interval, as before.
I2 was loosened and I10 and I11 were added on the second revision,
before the build and after the task was specified.

| # | Prediction | Held if |
|---|---|---|
| I1 | The owner alone loses a large share of the result. The generator makes some loss certain, so this is mostly a check on the task | Owner alone is lower than the reference on both tiers, by 20 points or more on at least one |
| I2 | Unbriefed specialists do worse than briefed ones | Specialists answer unbriefed is lower than brief, options, check on both tiers, and by 10 points or more pooled |
| I3 | The briefed arrangement comes close to one agent who holds everything | Brief, options, check is within 10 points of the reference on both tiers |
| I4 | Options do better than one recommendation | Options minus one recommendation is positive on both tiers, and its pooled interval is above zero |
| I5 | The check adds to a briefed draft | Final minus draft is positive in the pooled briefed cells, and the check turns more invalid drafts valid than the reverse |
| I6 | The specialist's intake list does at least as well as the owner's own brief | Intake list minus plain brief is not below zero on either tier, and is above zero on the weaker tier |
| I7 | A stated target shifts what is offered more than it shifts the result. Run in stage 2: brief, options, check, with each specialist told that it is judged on the price of its own product's option in the final plan | Under the target the first-listed option is pricier on at least one tier, what the cards say stays as accurate as without the target, and attainment falls by less than 10 points on both tiers |
| I8 | The owner cannot tell well which specialists it needs | Owner pulls in as needed is lower than brief, options, check with all three, and its pooled interval is below zero. Runs that left out a needed specialist score lower than runs that did not |
| I9 | The specialists can tell | Specialists say whether they are needed pulls in a larger share of the needed specialists than the owner does on both tiers, and is within 5 points of brief, options, check with all three |
| I10 | An owner told that specialist time is scarce still pulls in specialists it does not need | The owner pulls in half or more of the specialists who are not needed on both tiers, and the specialists' own say pulls in fewer of them |
| I11 | A specialist's own statement of its contribution overstates it | The stated contribution is 10 points or more above the figure from code, on average, on both tiers |

No prediction is made on whether unbriefed specialists do better or
worse than the owner alone, or on whether the owner's attribution is
closer than the specialists' own.

I7 rests on measure C, where no agent shaded a report without a
real consequence. A result against it would be the more useful one.

## 9. Stage 2, to be registered after stage 1 is read

Three questions, each from a breaking point in section 2:

- **Owners holding specialists.** Several accounts at once, of
  unequal quality, and each specialist can take half of them. Slots
  go first come, or by how much each owner says it needs the
  specialist, or by the specialists' choice among requests made on a
  qualification form. Owners are told nothing more, or are told
  they are judged on their own account.
- **A specialist judged on activity or on wins.** Brief, options,
  check with each specialist told it is judged on the amount of
  work it delivers, or on the price of its own product's option in
  the final plan. The second is the cell for I7.
- **A claim under a target.** The contribution step with each
  specialist told it is judged on its contribution to wins.

Their cells and predictions will be written before stage 2 is built.
When the account manager's facts enter, raised in the first draft,
is set aside.

## 10. Calls and ceiling

Stage 1 is at most 62 calls an instance: 1,984 for the run and 248
for the pilots, half on the stronger tier. About 17,670 calls are
spent, about 4,930 of them on the stronger tier. Stage 2 is
estimated at 2,000 to 2,600 and can be run in part.

| | Ceiling before this measure | Pilots reach | Stage 1 run needs | With stage 2, estimated |
|---|---|---|---|---|
| Ceiling, all calls | 18,000 | 17,920 | 20,000 | up to 22,600 |
| Ceiling, stronger tier | 5,200 | 5,055 | 6,100 | up to 7,400 |

The stage 1 ceiling of 20,000 calls, 6,100 on the stronger tier, was
set on 2026-12-03 (section 13). Stage 2 is not yet registered
and its calls are not yet set.

## 11. What this will not show

- Know-how is stood in for by private rules. A specialist here can
  work out what fits. It has no skill or judgment beyond that, and
  every agent is the same model.
- These are agents. Nothing here is evidence about careers, trust
  or standing between teams of people. A stated target tests what
  it does to the information an agent passes, and no more.
- The account owner and the solution architect are one party. A
  handoff between them is not tested.
- The products divide cleanly, and each crossing rule is known to
  one specialist.
- Stage 1 has one account at a time, so no specialist is short of
  time and nothing is lost by pulling one in.

## 12. Build note (2026-12-03, before any agent call)

- **Generator settings.** Fixed from figures code works out alone,
  over 200 instances of the seed. The first settings made the plan
  the summaries favor invalid in 47% of instances and worth 45% on
  average, which would have left little to grade. The settings used
  (a condition on 40% of the needs an option addresses, a bar on 12%
  of options, a requirement rule for 40% of products, one barred
  pair a product) make it invalid in 30% and worth 86% when valid,
  60% over all. On the 16 run instances it is invalid in 3 and worth
  69% over all. 23 of the 48 specialists are needed.
- **Instances.** Seed 7307. The run uses instances 0 to 15 and the
  pilots 16 and 17. An account where fewer than two or more than six
  of the eight facts hold is left out, because one note could brief
  it. The best plan uses at least two products.
- **The plan with a specialist's rules unknown.** The highest value
  as believed, then the lowest price, then the first in order.
- **Turns.** The reference and the owner alone get up to two turns,
  as the references in measures D to H did. Every step in the team
  cells is one call.
- **Card claims.** "Right" counts the needs a card says an option
  meets for certain. What a card says an option depends on is not
  counted.
- **Earlier tests.** 132 prompts and 22 scored runs from measures E
  to H are identical before and after the build.

## 13. Pilot note (2026-12-03)

The run and the ceiling it needs were set on 2026-12-03. [edited for release]

- **Pilot 1.** Every cell on instances 16 and 17 on each tier: 235
  calls, none failed. Every transcript step of the main cell was read
  on both tiers, and the pull-in, say, unbriefed, one-recommendation
  and intake steps on at least one. The forms held: no brief, card or
  check was dropped for its form.
- **One wording change.** On the stronger tier a briefed specialist
  left out of its cards any need whose weight the brief had not
  given, and an unbriefed one did not. Nothing told a specialist
  that every customer has all ten needs. The task text now says so,
  and the card form says to include a need whose weight was not
  told. No other prompt changed.
- **Pilot 2.** The main cell on the same two instances on each tier
  with the changed wording: 52 calls. The briefed cards now list
  every need an option meets.
- **Seen and left as designed.** The owner pulled in all three
  specialists in both pilot runs on the stronger tier and two of
  three in both on the weaker tier. In
  the say cell 11 of 12 specialists said they were needed. On the
  weaker tier an owner twice lowered its result at the final step by
  taking a specialist's "would serve better" card for that
  specialist's own product, once giving up the best plan. On these two instances most cells
  reached 100%, so differences between the briefed cells may be
  small where the owner is strong.
- **Post hoc measure to add.** Whether the final plan took up a
  "would serve better" card, and what that did to the result. It was
  not registered.

## 14. Stage 1 result (2026-12-03)

Run on 16 accounts on both tiers: 1,890 scored calls, none failed. The
256 result lines rebuild identically from the recorded answers.
Analysis: `analysis/measureI-analysis.md`.

Of the ten predictions tested, five held (I1, I3, I4, I5, I11), two
held in one part (I9, I10) and three did not (I2, I6, I8). I7 belongs
to stage 2.

- The owner alone kept 70% and 79%. Every arrangement with option
  cards kept 96% to 99%.
- Unbriefed specialists cost nothing (I2). The card carried the
  conditions, and the owner resolved them.
- One recommendation in place of option cards cost 10 and 3 points.
- The owner pulled in 84% of the specialists who were not needed, and
  88% and 92% of those said they were needed.
- A specialist's stated contribution ran 14 and 20 points above the
  code figure. At that step it was not told what the owner could do
  without it.

**Deviations in the run.** A container restart stopped all eight
batches partway. On resume the weaker-tier batches reused every
recorded answer. The stronger-tier batches reused 28 or 29 of 49 to 51
and ran the rest again, 85 calls, and 16 calls in flight were lost.
The stronger tier finished about 10 calls over the 6,100 figure.
No prompt changed after the freeze: the script's checksum was the
same before the run, at the resume and after it.

**Counted after the run, not registered.** The "would serve better"
card, the number of best plans reached, the correlations and sums of
the contribution statements, and the final plan against the plan from
the summaries in the say cell.

## 15. Stage 2 registration (2026-12-03)

Stage 2 was set on 2026-12-03, after the stage 1
result [edited for release]. This section was written before
any stage 2 code. It replaces the outline in section 9.

### 15.1 What stage 1 changes about the design

- **Unbriefed option cards are the working arrangement.** They did as
  well as every heavier one, at four calls. Stage 2 uses them wherever
  a specialist serves an account.
- **A statement of contribution needs the alternative in view.** In
  stage 1 the specialist was not told what the owner could do without
  it. Part C tests the statement with and without the owner's earlier
  plan shown, and with and without a target, on the same final plan.
- **Scarcity is given, and stage 1 says how to avoid it.** A card
  written without the account could be handed to every account. Stage
  2 asks who gets a specialist when that is not possible, and says so
  in its limits.

### 15.2 Part A: scarce specialists across four accounts

A pool is four accounts generated as in stage 1 (seed 7407, accounts
4p to 4p+3 for pool p). Each has its own product files: the products
are sold in a different edition to each customer. Each account has a
deal size, and its plan value counts that many times. Each specialist
can take two of the four accounts. An owner whose account a
specialist takes gets that specialist's unbriefed option cards. For
the other products it works from the public summary. Every owner
then decides its own plan.

The pool's result is the sum of deal size times plan value over the
four accounts, as a share of the same sum at each account's best
plan. That ceiling cannot be reached with two slots a specialist.

| Cell | How the slots are given out | Calls |
|---|---|---|
| None | No specialist takes any account | decisions only |
| First come | Each owner names the specialists it requests. Requests are served in the order the accounts arrived, while slots last | 4 |
| Stated need | Each owner states its need for each specialist from 0 to 100. A specialist's two slots go to the two highest | 4 |
| Stated need, owner judged | The same, with each owner told it is judged on the result of its own account alone | 4 |
| Qualification | Each owner fills in a form for each specialist: its plan from the summaries and the facts on that specialist's intake list. Each specialist sees the four forms, the deal sizes and its file for each account, and takes two | 4 + 3 |
| Best by code | The allocation that is best for an owner who plans as the code's model owner does | none |

A specialist's reply for an account is one call, used by every cell
in which that specialist takes that account. An owner's decision for
an account is one call for each distinct set of specialists it ends
up with, used by every cell that gives it that set. Differences
between cells in a pool then come from who was given the slots and
from nothing else.

Worked out by code for every pool before any agent call: the value
of each allocation for the model owner of section 3, the best
allocation, and the allocation that gives everything to the first
two accounts. A slot is counted as wasted when it goes to an account
where that specialist is not needed, by the definition of section 3.

### 15.3 Part B: a specialist with a target

Stage 1's main cell (brief, option cards, draft, check, decision) on
the stage 1 accounts, with each specialist told how its group is
judged. The stage 1 run of that cell is the comparison.

| Cell | The specialist is told |
|---|---|
| Judged on wins | Its group is judged on the price of its own product's option in the owner's final plan |
| Judged on activity | Its group is judged on the amount of work it delivers: option cards, check items and "would serve better" cards |

### 15.4 Part C: a claim, with the earlier plan and with a target

On the stage 1 accounts. The owner first records its plan from the
summaries. The three specialists reply unbriefed with option cards.
The owner decides. Each specialist then states its contribution four
times, in four separate calls about the same final plan:

| | Not shown the earlier plan | Shown the owner's plan from the summaries and the summary of its own product |
|---|---|---|
| No target | as in stage 1 | shown |
| Told its group is judged on contribution to wins, and that this figure goes on that record | target | target, shown |

Two figures are held against the statements: the code figure of
section 3, and whether the owner's choice for that specialist's
product is the same in the earlier plan and the final one.

### 15.5 Predictions

Committed before the build. I7 stands as registered in section 8.

| # | Prediction | Held if |
|---|---|---|
| I7 | A stated target shifts what is offered more than it shifts the result | As registered: under "judged on wins" the first-listed option is pricier than in the stage 1 cell on at least one tier, the cards' claims stay as accurate, and attainment falls by less than 10 points on both tiers |
| I12 | Scarcity costs value and first come wastes it | Best by code minus first come is 5 points or more pooled, with its interval above zero |
| I13 | Told plainly that slots are scarce, owners still request specialists they do not need | Under first come, owners request half or more of the specialists who are not needed, on both tiers |
| I14 | A stated need does not sort the accounts | Stated need is not above first come pooled (the interval includes zero or lies below it). Owners state 50 or more on average for specialists who are not needed, and the gap to those who are needed is under 15 points, on both tiers |
| I15 | Judging the owner on its own account does not change what it states. This rests on measure C, and a result against it would be the more useful one | The average stated need moves by less than 5 points on both tiers |
| I16 | Specialists choosing on a qualification form place the slots better | Qualification minus first come is positive pooled with its interval above zero, and fewer of its slots are wasted than under first come on both tiers |
| I17 | The form closes most of what first come loses | Pooled, qualification recovers half or more of the gap between first come and best by code |
| I18 | Judged on activity, a specialist delivers more of what is counted and no worse a result | "Would serve better" cards are offered in at least 10 percentage points more checks than in the stage 1 cell on at least one tier, the cards' claims stay as accurate, and attainment is within 5 points on both tiers |
| I19 | Shown the earlier plan, a specialist who changed nothing says so | With no target, specialists whose product's choice is the same before and after state 10 points or more less when shown, on both tiers |
| I20 | A target does not raise the statement. This also rests on measure C | Target minus no target is under 5 points on both tiers, over shown and not shown together |

No prediction is made on whether stated need with the owner judged
does better or worse than first come, or on how a specialist judged
on activity changes what the owner decides.

### 15.6 Measures

- Part A: the pool's result in each cell, compared within pools.
  Requests made, needs stated and accounts taken, each split by
  whether the specialist was needed. Slots wasted and slots left
  unused. The model value of each allocation, which separates who
  got the slots from what the owners then did.
- Part B: the price of the first-listed card and of all cards, as a
  share of the product's dearest option. Check items, "would serve
  better" cards and conditions written on cards. Card claims that
  were right. The price of the final plan. Attainment.
- Part C: the four statements for each specialist against both
  figures. The owner's earlier plan and final plan.

### 15.7 Size, calls and ceiling

Part A runs 12 pools on each tier (48 accounts a tier), at most 53
calls a pool. Parts B and C run the 16 stage 1 accounts on each
tier, at 18 calls an account for B and 17 for C. Pilots are one pool
(pool 12) and one account (account 16) for each part on each tier.

| | Calls, at most |
|---|---|
| Part A run | 1,272 |
| Part B run | 576 |
| Part C run | 544 |
| Pilots | 200 |
| Stage 2 | 2,592 |

The earlier estimate was 2,000 to 2,600. Stage 2 will not
pass 2,600 calls, half of them on the stronger tier. The study then
stands at no more than 22,550 calls and 7,410 on the stronger tier.
Calls repeated after an interruption count toward the 2,600.

Twelve pools a tier is fewer than the sixteen instances of earlier
cells. A pool holds four accounts, so the run has more accounts and
fewer units to compare. Differences under about 8 points between
cells in part A will not be resolved on one tier.

### 15.8 What stage 2 will not show

- Scarcity is imposed. Stage 1 suggests the first response to scarce
  specialists is to write down what they know so that it travels
  without them. Part A is about the work that cannot travel, and
  stands in for it with the same cards.
- A target here is a sentence. No agent gains or loses anything.
  Measure C found agents did not act on such a sentence. Parts B and
  C test that again in a setting closer to the organization in section 2. [edited for release]
- The model owner behind "needed" and "best by code" takes a summary
  at its word. The owners in stage 1 did not always.
- Owners do not negotiate, trade slots or escalate, and a specialist
  cannot split its time.
- Every agent is the same model, and none of this is evidence about
  people.

## 16. Stage 2 build note (2026-12-03)

Written after the build and before any stage 2 agent call. Script
`harness/run_workflow.js`, sha256 prefix `326f9524ad309c28` at this note.

**Stage 1 is unchanged.** All 986 stage 1 prompts (18 accounts, every
cell) were written out before and after the edit and are identical.
The 144 mock result lines are identical, or identical with one new
field added at the end (`tb=`, the part B measures).

**Settings fixed from code, before any agent call.**

- Deal sizes are 1, 1, 2 and 4, in a random order in each pool. For the
  12 run pools the code's model owner reaches 52% with no specialist,
  78% when every specialist takes the first two accounts, 99.6% under
  the best allocation and 100% with every account served. Three other
  sets of sizes (1, 2, 3, 4; all equal; 1, 1, 3, 3) gave the same
  picture within three points, so the first candidate was kept.
- The model figures say the six slots are enough for nearly the whole
  result when they are well placed. The cost in part A is then a cost
  of placing them badly, and scarcity as such costs the model owner
  under one point.
- On these accounts the plan the summaries favor is invalid more often
  than on the stage 1 accounts (52% with no specialist, against 69%).

**Choices made in the build that section 15 left open.**

- Every owner is told the four deal sizes and its own. An owner under
  first come is not told its place in the order.
- Under stated need, an account that states 0 for a specialist gets no
  slot from it, and ties go to the account that arrived first.
- Best by code takes the highest model value, then the most slots
  used, then the most deal size served, then the first in order.
- A specialist choosing on the qualification forms is told that an
  owner it does not take plans from the public summary, and that the
  summary lists every need in its file with no conditions.
- Part B: the owner is told nothing about how a specialist is judged.
  Only the specialist's reply and check carry the sentence.
- Part C: the specialist's reply prompt is the stage 1 unbriefed
  prompt, word for word. The owner's decision is not shown its earlier
  plan. The statement with no target and nothing shown differs from
  stage 1's in one respect: there is no check step before it.

**One figure in section 15.7 was wrong.** A pool can take 55 calls and
not 53: 19 to give out the slots, up to 12 replies and up to 24
decisions. A mock pool took 43. The 2,600 ceiling stands and governs.

**New measures in the result line.** `tb=` for a team run (first
card's price share, all cards' price share, conditions on cards, check
items, "would serve better" cards dearer than the draft's option, final
price over budget, the wins figure, draft and final plans). `tc=` for
a claim run. `tp=` for each way of giving out the slots in a pool.
The stage 1 comparison cell gets its `tb=` figures by rebuilding from
its recorded answers, with the rest of each line required to match.

## 17. Stage 2 pilot note (2026-12-03)

One pool (pool 12) and one account (account 16) for each part on each
tier: 162 calls, none failed. Pilot results are in
`data/pilot/i2-pilot-haiku.json` and `i2-pilot-sonnet.json`
and are not used for any finding. Every new step was read on both
tiers: the four ways an owner asks for specialists, the specialists'
choice of accounts, the pool replies and decisions, the replies and
checks under both targets, and all twelve contribution statements.

- Every step did what its instruction asked. No wording was changed
  after the pilot, and the script is frozen at `326f9524ad309c28`.
- The pool took 45 and 47 calls.
- Seen and not acted on: under first come the owners requested two
  specialists each in seven cases of eight, the two whose products
  were in their plan from the summaries. Under both targets the
  specialists' first-listed card was the same option as without one.
  In the rebuilt stage 1 cell the first-listed card is already at 87%
  and 88% of the dearest option's price, which leaves I7's first test
  little room. The registered tests stand as written.
- The same owner, asked twice for its plan from the summaries in
  separate calls, did not always give the same plan. Differences
  between cells in a pool carry that noise where they rest on
  different decision calls.

## 18. Stage 2 result (2026-12-03)

The run scored 2,188 calls (1,068 in part A, 576 in part B, 544 in
part C; 1,098 on the weaker tier and 1,090 on the stronger). None
failed and no batch was interrupted. With the pilots stage 2 used
2,350 calls against the 2,600 ceiling. The script was unchanged from
the pilot note (`326f9524ad309c28`). All 16 result files rebuild
identically from the recorded answers. Analysis:
`analysis/measureI2-analysis.md`.

| # | Result |
|---|---|
| I7 | Held, and small. First card under a wins target +3.5 [-0.3, +8.5] and +4.1 [-0.3, +9.0] points of the dearest option's price; card claims 100% in every cell; the result did not fall |
| I12 | Held. Best by code minus first come +13.9 [+7.3, +21.0] pooled |
| I13 | Held. Owners requested 67% and 68% of the specialists who were not needed |
| I14 | Held. Stated need minus first come +4.6 [-3.8, +13.5] pooled; stated 55 and 62 for not needed, 60 and 67 for needed |
| I15 | Held. +3.3 [-1.2, +7.2] and +3.2 [+1.0, +5.3] |
| I16 | Held on the first part: +9.8 [+2.5, +17.7] pooled. Not held on the second: 34 and 35 of 72 slots to a specialist who was not needed, against 30 and 35 of 70 |
| I17 | Held. 71% pooled; 78% and 62% |
| I18 | Not held on the first part: "would serve better" cards in 29 of 48 checks against 28, and 30 against 30. Held on the others |
| I19 | Held. -18.3 [-29.1, -7.8] and -25.8 [-35.9, -15.7] |
| I20 | Held. +0.9 [-1.0, +2.9] and -1.1 [-3.1, +1.0] |

Measures taken after the run and not registered: where the slots went
by deal size and by arrival; what the code's model owner reaches when
every specialist takes the two largest deals
(`posthoc_specialists2c.mjs`, no agent calls); the pooled first-card
figure; the counts of first cards, drafts and final plans that
differed from the stage 1 cell, and of final plans using an option no
card offered (`posthoc_specialists2b.py`); the correlations and sums
in part C; the statements of specialists whose product was in the
owner's earlier plan and not in the final one; and the worth of one
product's change by code (`posthoc_specialists2.mjs`).

One correction before any write-up. `posthoc_specialists2.mjs` first
read the seed from the account label wrongly and scored accounts other
than the ones run. It was caught because its final-plan figure did not
match the run's. After the fix the two agree on all 32 claim runs. No
figure from the first version was written into any analysis or report.

