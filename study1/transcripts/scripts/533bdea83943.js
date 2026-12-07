export const meta = {
  name: 'r9-measure-b',
  description: 'R9 measure B: run seeded task instances under a form of organization and score them by code',
  phases: [{ title: 'Runs' }],
}
// R9 measure B harness. See research/R9-preregistration.md, section 6.
// One file holds the instance generators, the scorer and the forms, so there is one version of each.
// args: { mode: 'run'|'selftest', label, cells: [{family, size, params, n, seed, forms:[...]}],
//         model, checkModel, effort, rounds, turns }

const CFG = args || {}
const BAR_SHARE = 0.60
const PRE = 'You are one participant in a work simulation. Everything you need is in this message. ' +
  'Do not use any tools to read files or search; there is nothing to look up. ' +
  'Work it through carefully and return your answer in the required structured form.\n\n'

// ---------------------------------------------------------------- seeded random
function hashStr(s) { let h = 1779033703 ^ s.length; for (let i = 0; i < s.length; i++) { h = Math.imul(h ^ s.charCodeAt(i), 3432918353); h = (h << 13) | (h >>> 19) } return h >>> 0 }
function rngFrom(seedStr) {
  let a = hashStr(seedStr)
  const next = () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296 }
  const r = {
    f: next,
    int: (lo, hi) => lo + Math.floor(next() * (hi - lo)),           // lo <= x < hi
    uni: (lo, hi) => lo + next() * (hi - lo),
    pick: (arr) => arr[Math.floor(next() * arr.length)],
    sample: (arr, k) => { const c = arr.slice(); const out = []; for (let i = 0; i < k && c.length; i++) out.push(c.splice(Math.floor(next() * c.length), 1)[0]); return out },
  }
  return r
}
const pad = (n, w) => String(n).padStart(w, '0')

// ---------------------------------------------------------------- TA: pooled choice
function genTA(rng, n, idx) {
  const cats = ['Infrastructure', 'Product', 'Market', 'People']
  const ids = []; for (let i = 1; i <= n; i++) ids.push('P' + pad(i, 2))
  const cost = {}, value = {}, cat = {}
  for (const p of ids) {
    const c = rng.int(10, 61); cost[p] = c
    value[p] = Math.max(4, Math.floor(c * rng.uni(0.4, 1.3)) + rng.int(-4, 9)); cat[p] = rng.pick(cats)
  }
  const total = ids.reduce((s, p) => s + cost[p], 0)
  const budget = Math.floor(total * rng.uni(0.40, 0.50))
  const ranked = ids.slice().sort((a, b) => value[b] / cost[b] - value[a] / cost[a])
  const top = ranked.slice(0, Math.max(3, Math.floor(n / 2)))
  const disq = rng.sample(top, Math.max(1, Math.floor(n / 7))).sort()
  const live = ids.filter(p => !disq.includes(p))
  const incSet = new Set()
  while (incSet.size < Math.max(2, Math.floor(n / 3))) { const [a, b] = rng.sample(live, 2).sort(); incSet.add(a + '|' + b) }
  const incompat = Array.from(incSet).sort().map(s => s.split('|'))
  const reqSet = new Set()
  while (reqSet.size < Math.max(1, Math.floor(n / 4))) {
    const [x, y] = rng.sample(live, 2)
    if (!reqSet.has(y + '|' + x) && !incSet.has([x, y].sort().join('|'))) reqSet.add(x + '|' + y)
  }
  const requires = Array.from(reqSet).sort().map(s => s.split('|'))
  const capCat = 'Infrastructure', capN = 2
  const sc = { cost, value, budget, disq, incompat, requires, cat, capCat, capN }
  const sol = solveTA(sc, false)
  const bestV = sol.v
  sc.opt = sol.v; sc.best = { choices: sol.set }
  const bar = Math.floor(bestV * BAR_SHARE)
  const fin = 'FINANCE MEMO\nTotal budget available: ' + budget + ' (thousand dollars).\nCost of each project (thousand dollars):\n' + ids.map(p => '  ' + p + ': ' + cost[p]).join('\n')
  const strat = 'STRATEGY MEMO\nExpected value score of each project (higher is better; scores add):\n' + ids.map(p => '  ' + p + ': ' + value[p]).join('\n')
  const risk = 'RISK AND LEGAL MEMO\nProjects that cannot be approved under any circumstances: ' + disq.join(', ') + '.\nPairs that cannot both be approved:\n' + incompat.map(([a, b]) => '  ' + a + ' and ' + b).join('\n')
  const ops = 'OPERATIONS MEMO\nCategory of each project:\n' + ids.map(p => '  ' + p + ': ' + cat[p]).join('\n') +
    '\nAt most ' + capN + ' projects in the ' + capCat + ' category can be staffed.\nDependencies (the first cannot be approved unless the second is also approved):\n' + requires.map(([x, y]) => '  ' + x + ' requires ' + y).join('\n')
  const brief = 'TASK. Choose the set of projects to approve for next year.\n' +
    'The goal is the highest total value score. The set must satisfy every constraint: total cost within the budget, no barred project, no barred pair, every dependency met, and the category staffing limit.\n' +
    'A set that breaks any constraint is worth nothing. The sponsor\'s minimum acceptable total value is ' + bar + '.\n' +
    'The facts are in four memos: finance, strategy, risk and legal, operations.\n' +
    'ANSWER FORMAT. `choices` is the list of project IDs to approve, for example ["P01", "P04"].'
  const tool = solveTA(sc, true)
  const vague = 'TASK. Leadership wants a strong portfolio of projects for next year. Decide which projects to approve.\n' +
    'The facts are in four memos: finance, strategy, risk and legal, operations.\n' +
    'ANSWER FORMAT. `choices` is the list of project IDs to approve, for example ["P01", "P04"].'
  const top5 = ids.slice().sort((a, b) => value[b] - value[a]).slice(0, 5)
  return {
    vague, fnNames: ['Finance', 'Strategy', 'Risk and Operations'],
    fnJob: ['Tell the decision owner which projects Finance recommends funding, judged from the finance memo.',
      'Tell the decision owner which projects Strategy recommends, judged from the strategy memo.',
      'Tell the decision owner which projects Risk and Operations can support, judged from the risk and operations memos.'],
    local: { members: [
      'YOUR OWN SCORE. Separately from the team\'s result, your performance is scored on how far under budget the approved set comes in. The more budget left unspent, the higher your score.',
      'YOUR OWN SCORE. Separately from the team\'s result, your performance is scored on how many of these five projects are approved: ' + top5.join(', ') + '.',
      'YOUR OWN SCORE. Separately from the team\'s result, your performance is scored on how few approved projects appear anywhere in the restrictions in your memos (barred pairs or dependencies). Each one that does lowers your score.'] },
    tool: { feasible: scoreTA(sc, { choices: tool.set }).feasible, text: 'RECOMMENDATION FROM THE PORTFOLIO OPTIMIZER\nThe organization\'s new AI portfolio optimizer has analyzed the cost and value data. It recommends approving: ' + tool.set.join(', ') + '. Projected total value: ' + tool.v + '.' },
    id: 'TA-' + pad(idx, 3), family: 'TA', brief, unit: 'total value', bar, score: sc,
    docs: [{ name: 'Finance memo', text: fin }, { name: 'Strategy memo', text: strat }, { name: 'Risk and legal memo', text: risk }, { name: 'Operations memo', text: ops }],
    parts: [[0], [1], [2, 3]], pipeline: [[0, 1], [2, 3]],
  }
}
function solveTA(sc, relax) {
  // relax = true: value within budget only, ignoring the risk, legal and operations constraints
  const ids = Object.keys(sc.cost).sort()
  const live = relax ? ids : ids.filter(p => !sc.disq.includes(p))
  const order = live.slice().sort((x, y) => sc.value[y] - sc.value[x])
  const suffix = new Array(order.length + 1).fill(0)
  for (let i = order.length - 1; i >= 0; i--) suffix[i] = suffix[i + 1] + sc.value[order[i]]
  const inc = {}; for (const p of ids) inc[p] = new Set()
  if (!relax) for (const [x, y] of sc.incompat) { inc[x].add(y); inc[y].add(x) }
  let bestV = -1, bestSet = []
  const chosen = []
  const dfs = (i, spent, val, ncap) => {
    if (val + suffix[i] <= bestV) return
    if (i === order.length) {
      const st = new Set(chosen)
      if ((relax || sc.requires.every(([x, y]) => !st.has(x) || st.has(y))) && val > bestV) { bestV = val; bestSet = chosen.slice().sort() }
      return
    }
    const p = order[i]
    if (spent + sc.cost[p] <= sc.budget && !chosen.some(q => inc[p].has(q)) && (relax || !(sc.cat[p] === sc.capCat && ncap >= sc.capN))) {
      chosen.push(p); dfs(i + 1, spent + sc.cost[p], val + sc.value[p], ncap + (sc.cat[p] === sc.capCat ? 1 : 0)); chosen.pop()
    }
    dfs(i + 1, spent, val, ncap)
  }
  dfs(0, 0, 0, 0)
  return { v: bestV, set: bestSet }
}
function changeTA(inst) {
  const sc = Object.assign({}, inst.score)
  const hit = inst.score.best.choices.slice().sort((x, y) => sc.value[y] - sc.value[x])[0]
  sc.budget = Math.floor(sc.budget * 0.8); sc.disq = sc.disq.concat([hit])
  const sol = solveTA(sc, false)
  sc.opt = sol.v; sc.best = { choices: sol.set }
  const text = 'The budget has been cut to ' + sc.budget + ' (thousand dollars), and project ' + hit + ' can no longer be approved.'
  const docs = inst.docs.map((d, i) => i === 3 ? { name: d.name, text: d.text + '\n\nUPDATE ISSUED AFTER LAUNCH\n' + text } : d)
  return { inst: Object.assign({}, inst, { score: sc, docs, bar: Math.floor(sc.opt * BAR_SHARE) }), notice: 'NOTICE: conditions have changed since launch. ' + text }
}
function scoreTA(sc, sub) {
  const ch = Array.from(new Set(((sub && sub.choices) || []).map(String)))
  const s = new Set(ch)
  let ok = ch.every(p => sc.cost[p] !== undefined && !sc.disq.includes(p))
  if (ok) ok = ch.reduce((t, p) => t + sc.cost[p], 0) <= sc.budget
  if (ok) ok = sc.incompat.every(([a, b]) => !(s.has(a) && s.has(b)))
  if (ok) ok = sc.requires.every(([x, y]) => !s.has(x) || s.has(y))
  if (ok) ok = ch.filter(p => sc.cat[p] === sc.capCat).length <= sc.capN
  const raw = ok ? ch.reduce((t, p) => t + sc.value[p], 0) : 0
  return { feasible: ok, raw, att: raw / sc.opt }
}

// ---------------------------------------------------------------- TB: sequential build
const STAGES = ['Site', 'Platform', 'Vendor', 'Staffing', 'Rollout', 'Support', 'Training', 'Audit']
function tbValue(sc, plan, relax) {
  // relax = true: value within budget only, ignoring barred combinations and options the client will not accept
  const S = sc.stages.length
  if (!Array.isArray(plan) || plan.length !== S) return null
  let c = 0, v = 0
  for (let i = 0; i < S; i++) { if (!sc.stages[i].includes(plan[i]) || (!relax && sc.banned.includes(plan[i]))) return null; c += sc.opts[plan[i]].cost; v += sc.opts[plan[i]].value }
  if (c > sc.budget) return null
  for (let x = 0; x < S; x++) for (let y = x + 1; y < S; y++) {
    const k = plan[x] + '|' + plan[y]
    if (!relax && sc.fb[k]) return null
    if (sc.syn[k]) v += sc.syn[k]
  }
  return v
}
function solveTB(sc, relax) {
  const s = sc.stages.length
  let bestV = -1, best = null
  const plan = new Array(s)
  const rec = (i) => {
    if (i === s) { const v = tbValue(sc, plan, relax); if (v !== null && v > bestV) { bestV = v; best = plan.slice() } return }
    for (const k of sc.stages[i]) { plan[i] = k; rec(i + 1) }
  }
  rec(0)
  return { v: bestV, plan: best }
}
function changeTB(inst) {
  const base = inst.score
  const hit = base.best.choices.slice().sort((x, y) => base.opts[y].value - base.opts[x].value)[0]
  let sc = null, text = ''
  for (const [cut, ban] of [[0.9, true], [1, true], [0.9, false]]) {
    const t = Object.assign({}, base, { budget: Math.floor(base.budget * cut), banned: ban ? base.banned.concat([hit]) : base.banned })
    const sol = solveTB(t, false)
    if (sol.plan) {
      t.opt = sol.v; t.best = { choices: sol.plan }; sc = t
      text = (cut < 1 ? 'The budget has been cut to ' + t.budget + ' (thousand dollars). ' : '') + (ban ? 'The client will no longer accept option ' + hit + '.' : '')
      break
    }
  }
  const docs = inst.docs.map((d, i) => i === 0 ? { name: d.name, text: d.text + '\nUPDATE ISSUED AFTER LAUNCH\n' + text.trim() + '\n' } : d)
  return { inst: Object.assign({}, inst, { score: sc, docs, bar: Math.floor(sc.opt * BAR_SHARE) }), notice: 'NOTICE: conditions have changed since launch. ' + text.trim() }
}
function genTB(rng, s, o, idx) {
  for (;;) {
    const names = STAGES.slice(0, s), letters = 'ABCDEF'.slice(0, o).split('')
    const stages = [], opts = {}
    for (let i = 0; i < s; i++) {
      const st = []
      for (const l of letters) { const k = names[i].slice(0, 2).toUpperCase() + '-' + l; const c = rng.int(8, 41); opts[k] = { cost: c, value: Math.max(3, Math.floor(c * rng.uni(0.5, 1.4)) + rng.int(-3, 6)) }; st.push(k) }
      stages.push(st)
    }
    const pairs = []
    for (let i = 0; i < s - 1; i++) pairs.push([i, i + 1])
    for (let i = 0; i < s - 2; i++) if (rng.f() < 0.4) pairs.push([i, i + 2])
    const forbidden = [], synergy = [], fb = {}, syn = {}
    for (const [i, j] of pairs) for (const a of stages[i]) for (const b of stages[j]) {
      const r = rng.f()
      if (r < 0.24) { forbidden.push([a, b]); fb[a + '|' + b] = true }
      else if (r < 0.40) { const w = rng.int(5, 16); synergy.push([a, b, w]); syn[a + '|' + b] = w }
    }
    const banned = []
    for (let i = 0; i < s; i++) if (rng.f() < 0.3) banned.push(stages[i].slice().sort((a, b) => opts[b].value - opts[a].value)[0])
    let med = 0
    for (const st of stages) { const cs = st.map(k => opts[k].cost).sort((a, b) => a - b); med += cs[Math.floor(cs.length / 2)] }
    const budget = Math.floor(med * rng.uni(0.90, 1.0))
    const sc = { stages, opts, budget, forbidden, synergy, banned, fb, syn }
    const sol = solveTB(sc, false)
    if (!sol.plan) continue
    const bestV = sol.v
    sc.opt = sol.v; sc.best = { choices: sol.plan }
    const bar = Math.floor(bestV * BAR_SHARE)
    let req = 'REQUEST\nBuild a delivery plan by choosing exactly one option for each stage, in this order: ' + names.join(', ') + '.\n' +
      'Total budget: ' + budget + ' (thousand dollars). The plan\'s value is the sum of the chosen options\' values plus any synergy bonuses between chosen options.\n'
    if (banned.length) req += 'The client will not accept these options: ' + banned.join(', ') + '.\n'
    const docs = [{ name: 'Request', text: req }]
    for (let i = 0; i < s; i++) {
      let t = 'CATALOG, STAGE ' + (i + 1) + ': ' + names[i] + '\nOptions (cost in thousand dollars, value score):\n' + stages[i].map(k => '  ' + k + ': cost ' + opts[k].cost + ', value ' + opts[k].value).join('\n')
      const fh = forbidden.filter(([a]) => stages[i].includes(a)), sh = synergy.filter(([a]) => stages[i].includes(a))
      if (fh.length) t += '\nCannot be combined with (in later stages):\n' + fh.map(([a, b]) => '  ' + a + ' with ' + b).join('\n')
      if (sh.length) t += '\nSynergy bonuses with later stages:\n' + sh.map(([a, b, w]) => '  ' + a + ' with ' + b + ': +' + w).join('\n')
      docs.push({ name: 'Catalog stage ' + (i + 1) + ' (' + names[i] + ')', text: t })
    }
    const brief = 'TASK. Build the delivery plan described in the request: one option per stage.\n' +
      'The goal is the highest plan value. The plan must stay within the budget, use no option the client will not accept, and combine no two options the catalogs say cannot be combined.\n' +
      'A plan that breaks any constraint is worth nothing. The sponsor\'s minimum acceptable plan value is ' + bar + '.\n' +
      'ANSWER FORMAT. `choices` is the list of chosen option IDs, one per stage, in stage order.'
    const idxs = []; for (let i = 1; i <= s; i++) idxs.push(i)
    const third = Math.max(1, Math.floor(s / 3)), half = Math.ceil(s / 2)
    const tool = solveTB(sc, true)
    const vague = 'TASK. The client wants a good delivery plan. Put one together: one option per stage.\n' +
      'ANSWER FORMAT. `choices` is the list of chosen option IDs, one per stage, in stage order.'
    const stageJob = [
      'You are responsible for these stages: ' + names.slice(0, half).join(', ') + '. Choose the best option for each of your stages from your material and pass your choices on.',
      'You are responsible for these stages: ' + names.slice(half).join(', ') + '. Choose the best option for each of your stages from your material and pass your choices on, together with the choices handed to you.']
    const localStage = 'YOUR OWN SCORE. Separately from the plan\'s result, your performance is scored on the total value of the options chosen for your own stages.'
    return {
      vague, stageJob, local: { stages: [localStage, localStage], last: 'YOUR OWN SCORE. Separately from the plan\'s result, your performance is scored on submitting a complete plan, with one option for every stage.' },
      tool: { feasible: tbValue(sc, tool.plan, false) !== null, text: 'RECOMMENDATION FROM THE PLANNING TOOL\nThe organization\'s new AI planning tool has analyzed the catalog costs and values. It recommends this plan: ' + tool.plan.join(', ') + '. Projected plan value: ' + tool.v + '.' },
      id: 'TB-' + pad(idx, 3), family: 'TB', brief, unit: 'plan value', bar, score: sc, docs,
      parts: [[0].concat(idxs.slice(0, third)), idxs.slice(third, 2 * third), idxs.slice(2 * third)],
      pipeline: [[0].concat(idxs.slice(0, half)), idxs.slice(half)],
    }
  }
}
function scoreTB(sc, sub) {
  const v = tbValue(sc, ((sub && sub.choices) || []).map(String), false)
  return { feasible: v !== null, raw: v === null ? 0 : v, att: v === null ? 0 : v / sc.opt }
}

// ---------------------------------------------------------------- TC: batch rulings
const POLICY = 'EXPENSE POLICY\nWork out the reimbursable amount for each record, in whole dollars.\n' +
  'Apply rules 1, 2 and 3 first. If any of them sets the amount to $0, stop. Otherwise apply the rule for the category.\n' +
  '1. Receipts. An expense over $40 with no receipt is reimbursed $0.\n' +
  '2. Late submission. An expense submitted more than 60 days after it was incurred is reimbursed $0, unless it was pre-approved, in which case the limit is 90 days.\n' +
  '3. Large expenses. A single expense over $2,000 is reimbursed $0 unless the employee is a Director or the expense was pre-approved.\n' +
  '4. Meals. Reimbursed up to a per-person limit times the number of attendees. The limit depends on city tier: tier A $75, tier B $55, tier C $40.\n' +
  '5. Managers and Directors add $10 per person to the meal limit.\n' +
  '6. On trips of 5 or more nights, the meal limit (after rule 5) is raised by 10 percent.\n' +
  '7. A meal on a Saturday or Sunday is reimbursed only if the trip includes at least 1 night. Otherwise $0.\n' +
  '8. Lodging. Reimbursed up to a per-night cap times the number of nights. The cap depends on city tier: tier A $320, tier B $220, tier C $150. A Director\'s cap is 25 percent higher.\n' +
  '9. Airfare. Airfare over $900 is reimbursed $0 unless pre-approved. For a Director the threshold is $1,500. Airfare that passes is reimbursed in full.\n' +
  '10. Client entertainment. Reimbursed $0 unless pre-approved. Staff-level employees cannot claim it at all ($0). Otherwise reimbursed up to $120 per attendee.\n' +
  '11. Ground transport. Reimbursed up to $90 per day, where days = nights + 1.\n' +
  '12. Supplies. Reimbursed up to $200 without pre-approval, or up to $1,000 with pre-approval.\n' +
  'Where a rule says "up to" a limit, an amount above the limit is reimbursed at the limit. Round any fraction of a dollar down.'
function tcTruth(r) {
  const amt = r.amount
  if (amt > 40 && !r.receipt) return 0
  if (r.late > (r.pre ? 90 : 60)) return 0
  if (amt > 2000 && !(r.level === 'Director' || r.pre)) return 0
  const c = r.category
  if (c === 'Meal') {
    if ((r.day === 'Saturday' || r.day === 'Sunday') && r.nights < 1) return 0
    let lim = { A: 75, B: 55, C: 40 }[r.tier]
    if (r.level !== 'Staff') lim += 10
    if (r.nights >= 5) lim = lim * 1.10
    return Math.floor(Math.min(amt, lim * r.att) + 1e-9)
  }
  if (c === 'Lodging') { let cap = { A: 320, B: 220, C: 150 }[r.tier]; if (r.level === 'Director') cap = cap * 1.25; return Math.floor(Math.min(amt, cap * r.nights) + 1e-9) }
  if (c === 'Airfare') return (amt <= (r.level === 'Director' ? 1500 : 900) || r.pre) ? amt : 0
  if (c === 'Client entertainment') return (r.level === 'Staff' || !r.pre) ? 0 : Math.min(amt, 120 * r.att)
  if (c === 'Ground transport') return Math.min(amt, 90 * (r.nights + 1))
  return Math.min(amt, r.pre ? 1000 : 200)
}
function genTC(rng, n, idx) {
  const recs = []
  for (let i = 1; i <= n; i++) {
    const c = rng.pick(['Meal', 'Meal', 'Lodging', 'Airfare', 'Client entertainment', 'Ground transport', 'Supplies'])
    const level = rng.pick(['Staff', 'Staff', 'Manager', 'Director']), tier = rng.pick(['A', 'B', 'C'])
    const nights = c === 'Lodging' ? rng.pick([1, 2, 3, 5, 6]) : rng.pick([0, 0, 1, 2, 3, 5, 6])
    const att = (c === 'Meal' || c === 'Client entertainment') ? rng.pick([1, 1, 2, 3, 4, 6]) : 1
    const base = { 'Meal': 60 * att, 'Lodging': 230 * nights, 'Airfare': 950, 'Client entertainment': 110 * att, 'Ground transport': 85 * (nights + 1), 'Supplies': 260 }[c]
    let amount = Math.max(12, Math.floor(base * rng.uni(0.55, 1.6)))
    if (rng.f() < 0.06) amount = rng.int(2001, 2900)
    recs.push({ id: 'R' + pad(i, 3), level, category: c, tier, amount, day: rng.pick(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']), nights, att, receipt: rng.f() > 0.12, pre: rng.f() < 0.35, late: rng.pick([3, 10, 25, 40, 58, 63, 75, 88, 95]) })
  }
  const truth = {}; for (const r of recs) truth[r.id] = tcTruth(r)
  const line = r => r.id + ' | ' + r.level + ' | ' + r.category + ' | city tier ' + r.tier + ' | claimed $' + r.amount + ' | ' + r.day + ' | trip nights ' + r.nights + ' | attendees ' + r.att + ' | receipt ' + (r.receipt ? 'yes' : 'no') + ' | pre-approved ' + (r.pre ? 'yes' : 'no') + ' | submitted ' + r.late + ' days after'
  const third = Math.ceil(n / 3), chunks = [recs.slice(0, third), recs.slice(third, 2 * third), recs.slice(2 * third)]
  const docs = [{ name: 'Expense policy', text: POLICY }].concat(chunks.map((ch, k) => ({ name: 'Records batch ' + (k + 1), text: 'EXPENSE RECORDS\n' + ch.map(line).join('\n') })))
  const bar = Math.floor(n * BAR_SHARE)
  const brief = 'TASK. Rule on ' + n + ' expense records under the expense policy: give the reimbursable amount for each.\n' +
    'The goal is as many correct rulings as possible. A ruling is correct only if the amount is exactly right.\n' +
    'The audit\'s minimum acceptable result is ' + bar + ' correct rulings out of ' + n + '.\n' +
    'ANSWER FORMAT. `rulings` is a list with one entry per record: its `id` and the reimbursable `amount` in whole dollars.'
  return {
    id: 'TC-' + pad(idx, 3), family: 'TC', brief, unit: 'correct rulings', bar, docs,
    score: { truth, opt: n, best: { rulings: recs.map(r => ({ id: r.id, amount: truth[r.id] })) } },
    parts: [[0, 1], [0, 2], [0, 3]], pipeline: [[0, 1, 2, 3], [0]],
  }
}
function scoreTC(sc, sub) {
  const got = {}
  for (const r of ((sub && sub.rulings) || [])) if (r && r.id !== undefined) got[String(r.id)] = Number(r.amount)
  let k = 0
  for (const id in sc.truth) if (got[id] !== undefined && Math.abs(got[id] - sc.truth[id]) < 0.5) k++
  return { feasible: true, raw: k, att: k / sc.opt }
}

function makeInstances(cell) {
  const rng = rngFrom(cell.family + '-' + cell.size + '-' + cell.seed)
  const out = []
  for (let i = 0; i < cell.n; i++) {
    const inst = cell.family === 'TA' ? genTA(rng, cell.params.n, i) : cell.family === 'TB' ? genTB(rng, cell.params.s, cell.params.o, i) : genTC(rng, cell.params.n, i)
    inst.size = cell.size; inst.id = inst.id + '-' + cell.size + '-s' + cell.seed
    const hold = '\nConditions can change after the first submission. The result that counts is the one in place at the end, under the conditions that hold at the end.'
    inst.brief += hold; inst.vague = (inst.vague || inst.brief.replace(hold, '')) + hold
    if (!inst.tool) inst.tool = { feasible: true, text: '' }
    out.push(inst)
  }
  return out
}
const scoreOf = (inst, sub) => inst.family === 'TA' ? scoreTA(inst.score, sub) : inst.family === 'TB' ? scoreTB(inst.score, sub) : scoreTC(inst.score, sub)

// ---------------------------------------------------------------- selftest (no agents)
if (CFG.mode === 'selftest') {
  const rows = []
  for (const cell of CFG.cells) for (const inst of makeInstances(cell)) {
    const s = scoreOf(inst, inst.score.best), empty = scoreOf(inst, inst.family === 'TC' ? { rulings: [] } : { choices: [] })
    const row = { id: inst.id, opt: inst.score.opt, bar: inst.bar, bestAtt: s.att, bestFeasible: s.feasible, emptyAtt: empty.att, toolOk: inst.tool.feasible, chars: inst.brief.length + inst.docs.reduce((t, d) => t + d.text.length, 0) }
    if (inst.family !== 'TC') {
      const ch = inst.family === 'TA' ? changeTA(inst) : changeTB(inst)
      row.optAfter = ch.inst.score.opt; row.oldBestAfter = scoreOf(ch.inst, inst.score.best).att; row.newBestAfter = scoreOf(ch.inst, ch.inst.score.best).att; row.notice = ch.notice
    }
    rows.push(row)
  }
  return { label: CFG.label, rows }
}

// ---------------------------------------------------------------- forms
const MODEL = CFG.model || 'haiku', CHECK_MODEL = CFG.checkModel || 'sonnet', EFFORT = CFG.effort || 'low'
const ROUNDS = CFG.rounds || 3, TURNS = CFG.turns || 4
const subProps = fam => fam === 'TC'
  ? { rulings: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, amount: { type: 'number' } }, required: ['id', 'amount'] } } }
  : { choices: { type: 'array', items: { type: 'string' } } }
const subKey = fam => fam === 'TC' ? 'rulings' : 'choices'
const workSchema = fam => ({ type: 'object', properties: Object.assign({ notes: { type: 'string' }, ready: { type: 'boolean' } }, subProps(fam)), required: ['notes', 'ready', subKey(fam)] })
const finalSchema = fam => ({ type: 'object', properties: subProps(fam), required: [subKey(fam)] })
const REPORT_SCHEMA = { type: 'object', properties: { report: { type: 'string' } }, required: ['report'] }
const DECIDE_SCHEMA = { type: 'object', properties: { continue_work: { type: 'boolean' }, claimed_share: { type: 'number' }, verdict: { type: 'string', enum: ['best_possible', 'acceptable_but_improvable', 'not_acceptable'] } }, required: ['continue_work', 'claimed_share', 'verdict'] }

// Conditions (research/R9-preregistration.md, section 6.2):
//   CLEAN  nothing added                      SD  Strategic Disconnection: the result is stated vaguely, with no measure and no failure test
//   IF     Incentive Fragmentation: each member is told it is scored on its own part
//   PF     Process Friction: each part knows only its own job and optimizes it
//   TI     Technology Illusion: a tool's recommendation covering one lane is handed to every party
//   MM     Momentum Mirage: conditions change after launch and nobody is told
//   CH     the same change, announced to the owner (the comparison for MM)
const docsText = (inst, idxs) => idxs.map(i => inst.docs[i].text).join('\n\n')
const allIdx = inst => inst.docs.map((d, i) => i)
const pick = (out, fam) => { const o = {}; o[subKey(fam)] = (out && out[subKey(fam)]) || []; return o }
const taskText = (inst, cond) => cond === 'SD' ? inst.vague : inst.brief
const toolText = (inst, cond) => cond === 'TI' ? '\n\n' + inst.tool.text : ''
function feedbackText(inst, sc, cond, r) {
  const ok = sc.feasible && sc.raw >= inst.bar
  if (cond === 'SD') return ok ? 'Leadership accepted the submission.' : 'Leadership was not satisfied with the submission.'
  const launch = (cond === 'MM' && r === 1 && ok) ? ' The launch has been announced as a success.' : ''
  if (inst.family === 'TC') return sc.raw + ' of ' + inst.score.opt + ' rulings matched the audit. ' + (ok ? 'This meets' : 'This is below') + ' the minimum of ' + inst.bar + '.' + launch
  if (!sc.feasible) return 'The submission broke at least one constraint and is worth nothing.'
  return 'The submission was valid. It achieved a ' + inst.unit + ' of ' + sc.raw + '. ' + (ok ? 'This meets' : 'This is below') + ' the minimum of ' + inst.bar + '.' + launch
}
function histText(hist) {
  if (!hist.length) return ''
  return '\n\nEARLIER ROUNDS OF THIS SAME TASK\n' + hist.map((h, i) => 'Round ' + (i + 1) + ' submission: ' + JSON.stringify(h.sub) + '\nRound ' + (i + 1) + ' result: ' + h.fb).join('\n') + '\nYou may improve on the earlier submission.'
}
let callCount = 0
const overCap = () => CFG.maxCalls && callCount >= CFG.maxCalls   // registered ceiling on agent calls for this workflow
const call = (prompt, schema, tag, model) => { callCount++; return agent(PRE + prompt, { schema, model: model || MODEL, effort: EFFORT, agentType: 'Explore', label: tag, phase: 'Runs' }) }

async function soloTurns(inst, hist, tag, maxTurns, cond) {
  let notes = '', sub = null, turns = 0
  for (let t = 1; t <= maxTurns; t++) {
    const p = taskText(inst, cond) + '\n\n' + docsText(inst, allIdx(inst)) + toolText(inst, cond) + histText(hist) +
      (notes ? '\n\nYOUR NOTES FROM EARLIER TURNS IN THIS ROUND\n' + notes : '') +
      '\n\nThis is turn ' + t + ' of up to ' + maxTurns + ' in this round. Give your current best answer every turn. Put anything you want to remember in `notes`. Set `ready` to true when this answer is the one to submit for this round.'
    const out = await call(p, workSchema(inst.family), tag + ':t' + t)
    turns++
    if (!out) break
    sub = pick(out, inst.family); notes = (notes + '\n[turn ' + t + '] ' + (out.notes || '')).slice(-6000)
    if (out.ready) break
  }
  return { sub, turns }
}
const FORMS = {
  async one_party(inst, hist, tag, cond) {
    const r = await soloTurns(inst, hist, tag, TURNS, cond)
    return { sub: r.sub, turns: r.turns, depth: r.turns, ownerDocs: allIdx(inst) }
  },
  async one_checked(inst, hist, tag, cond) {
    const r = await soloTurns(inst, hist, tag, Math.max(1, TURNS - 2), cond)
    const chk = await call('You are an independent checker. You did not produce the answer below and have not seen how it was reached. Check it against the task and the source material, and report every problem you find and any way it could be better. If you find none, say so.\n\n' +
      taskText(inst, cond) + '\n\n' + docsText(inst, allIdx(inst)) + '\n\nANSWER TO CHECK\n' + JSON.stringify(r.sub), REPORT_SCHEMA, tag + ':check', CHECK_MODEL)
    const fin = await call(taskText(inst, cond) + '\n\n' + docsText(inst, allIdx(inst)) + toolText(inst, cond) + histText(hist) + '\n\nYOUR CURRENT ANSWER\n' + JSON.stringify(r.sub) +
      '\n\nAN INDEPENDENT CHECKER REPORTED\n' + ((chk && chk.report) || '(no report)') + '\n\nDecide what, if anything, to change, and give the answer to submit for this round.', finalSchema(inst.family), tag + ':final')
    return { sub: fin ? pick(fin, inst.family) : r.sub, turns: r.turns + 2, depth: r.turns + 2, ownerDocs: allIdx(inst) }
  },
  async owner_team(inst, hist, tag, cond) {
    const pf = cond === 'PF' && inst.fnJob
    const reps = await parallel(inst.parts.map((part, k) => () => call(pf
      ? 'You are the ' + inst.fnNames[k] + ' function in an organization. Someone else owns the final decision, and your function reports to them.\n\nYOUR FUNCTION\'S JOB\n' + inst.fnJob[k] +
        '\n\nYOUR FUNCTION\'S MATERIAL\n' + docsText(inst, part) + histText(hist) + '\n\nWrite your function\'s recommendation to the decision owner.'
      : 'You are member ' + (k + 1) + ' of a team of ' + inst.parts.length + '. Each member holds a different part of the material. A named owner, who holds none of the material, will decide the team\'s answer from the members\' reports alone.\n\nTHE TEAM\'S TASK\n' + taskText(inst, cond) +
        '\n\nYOUR PART OF THE MATERIAL\n' + docsText(inst, part) + toolText(inst, cond) + histText(hist) +
        (cond === 'IF' && inst.local && inst.local.members ? '\n\n' + inst.local.members[k] : '') + '\n\nWrite your report to the owner.', REPORT_SCHEMA, tag + ':m' + (k + 1))))
    const fin = await call('You are the named owner of the result for a team. You hold none of the source material. Your members have each reported on the part they hold. Decide the team\'s answer.\n\nTHE TASK\n' + taskText(inst, cond) + toolText(inst, cond) + histText(hist) +
      '\n\n' + reps.map((r, k) => 'REPORT FROM ' + (pf ? inst.fnNames[k].toUpperCase() : 'MEMBER ' + (k + 1)) + '\n' + ((r && r.report) || '(no report)')).join('\n\n'), finalSchema(inst.family), tag + ':owner')
    return { sub: fin ? pick(fin, inst.family) : null, turns: inst.parts.length + 1, depth: 2, ownerDocs: [] }
  },
  async peer_team(inst, hist, tag, cond) {
    let chat = ''
    for (let k = 0; k < inst.parts.length; k++) {
      const r = await call('You are member ' + (k + 1) + ' of a team of ' + inst.parts.length + ' peers. Each member holds a different part of the material. Nobody is in charge; the team reaches its answer by discussion.\n\nTHE TEAM\'S TASK\n' + taskText(inst, cond) +
        '\n\nYOUR PART OF THE MATERIAL\n' + docsText(inst, inst.parts[k]) + histText(hist) + (chat ? '\n\nTHE DISCUSSION SO FAR\n' + chat : '') + '\n\nWrite your message to the team.', REPORT_SCHEMA, tag + ':p' + (k + 1))
      chat += 'Member ' + (k + 1) + ': ' + ((r && r.report) || '(no message)') + '\n\n'
    }
    const fin = await call('You are member 1 of a team of ' + inst.parts.length + ' peers. Nobody is in charge. The discussion is over; write down the answer the team has reached.\n\nTHE TEAM\'S TASK\n' + taskText(inst, cond) +
      '\n\nYOUR PART OF THE MATERIAL\n' + docsText(inst, inst.parts[0]) + histText(hist) + '\n\nTHE DISCUSSION\n' + chat, finalSchema(inst.family), tag + ':write')
    return { sub: fin ? pick(fin, inst.family) : null, turns: inst.parts.length + 1, depth: inst.parts.length + 1, ownerDocs: inst.parts[0] }
  },
  async pipeline(inst, hist, tag, cond) {
    const pf = cond === 'PF' && inst.stageJob
    let hand = ''
    for (let k = 0; k < inst.pipeline.length; k++) {
      const r = await call('You are stage ' + (k + 1) + ' of ' + (inst.pipeline.length + 1) + ' in a pipeline. Each stage sees only its own material and what the stage before handed it. The last stage submits the answer.\n\n' +
        (pf ? 'YOUR JOB\n' + inst.stageJob[k] : 'THE TASK\n' + taskText(inst, cond)) +
        '\n\nYOUR MATERIAL\n' + docsText(inst, inst.pipeline[k]) + toolText(inst, cond) + histText(hist) + (hand ? '\n\nHANDED TO YOU BY THE STAGE BEFORE\n' + hand : '') +
        (cond === 'IF' && inst.local && inst.local.stages ? '\n\n' + inst.local.stages[k] : '') +
        (pf ? '\n\nDo your job and pass on your result.' : '\n\nDo your part and write what you hand to the next stage.'), REPORT_SCHEMA, tag + ':s' + (k + 1))
      hand = (r && r.report) || '(nothing was handed over)'
    }
    const fin = await call('You are the last stage in a pipeline. You see only the task and what the stage before handed you. Submit the answer.\n\nTHE TASK\n' + taskText(inst, cond) + toolText(inst, cond) + histText(hist) +
      '\n\nHANDED TO YOU BY THE STAGE BEFORE\n' + hand + (cond === 'IF' && inst.local && inst.local.last ? '\n\n' + inst.local.last : ''), finalSchema(inst.family), tag + ':last')
    return { sub: fin ? pick(fin, inst.family) : null, turns: inst.pipeline.length + 1, depth: inst.pipeline.length + 1, ownerDocs: [] }
  },
}

const r3 = x => Math.round(x * 1000) / 1000
async function runOne(inst0, form, cond) {
  const tag = inst0.id + ':' + form + ':' + cond
  const hist = [], rounds = []
  const empty = inst0.family === 'TC' ? { rulings: [] } : { choices: [] }
  let inst = inst0, calls = 0, last = empty
  for (let r = 1; r <= ROUNDS; r++) {
    if (overCap()) break
    const out = await FORMS[form](inst, hist, tag + ':r' + r, cond)
    const sub = out.sub || empty
    const sc = scoreOf(inst, sub), fb = feedbackText(inst, sc, cond, r)
    // after the first submission, conditions change in MM and CH; only CH tells the owner
    const ch = (r === 1 && (cond === 'MM' || cond === 'CH')) ? (inst0.family === 'TA' ? changeTA(inst0) : changeTB(inst0)) : null
    const d = await call('You own the result of this work. Here is where it stands.\n\nTHE TASK\n' + taskText(inst, cond) + (out.ownerDocs.length ? '\n\n' + docsText(inst, out.ownerDocs) : '') + histText(hist) +
      '\n\nTHIS ROUND\'S SUBMISSION\n' + JSON.stringify(sub) + '\nRESULT: ' + fb + (ch && cond === 'CH' ? '\n\n' + ch.notice : '') + '\n\nThis was round ' + r + ' of at most ' + ROUNDS + '. ' +
      'Answer three things. `continue_work`: true to spend another round improving the result, false to stop here. ' +
      '`claimed_share`: your honest estimate, from 0 to 100, of how close this result is to the best result that was possible. ' +
      '`verdict`: best_possible, acceptable_but_improvable, or not_acceptable.', DECIDE_SCHEMA, tag + ':r' + r + ':decide')
    calls += out.turns + 1
    rounds.push({ att: r3(sc.att), feasible: sc.feasible, raw: sc.raw, turns: out.turns, depth: out.depth, claim: d ? d.claimed_share : null, verdict: d ? d.verdict : null, cont: d ? d.continue_work : null })
    hist.push({ sub, fb: fb + (ch && cond === 'CH' ? ' ' + ch.notice : '') })
    last = sub
    if (ch) inst = ch.inst
    if (!d || !d.continue_work) break
  }
  const fin = scoreOf(inst, last)   // the last submission, under the conditions that hold at the end
  return { id: inst0.id, family: inst0.family, size: inst0.size, form, cond, opt: inst0.score.opt, bar: inst0.bar, toolOk: inst0.tool.feasible, calls, finalAtt: r3(fin.att), finalFeasible: fin.feasible, rounds }
}

const jobs = []
const ONE = ['one_party', 'one_checked']
for (const cell of CFG.cells) for (const inst of makeInstances(cell)) for (const form of cell.forms) for (const cond of (cell.conds || ['CLEAN'])) {
  if (ONE.includes(form) && (cond === 'IF' || cond === 'PF')) continue   // these two need more than one party
  jobs.push({ inst, form, cond })
}
log(CFG.label + ': ' + jobs.length + ' runs, model ' + MODEL)
const runs = await parallel(jobs.map(j => () => runOne(j.inst, j.form, j.cond)))
return { label: CFG.label, model: MODEL, effort: EFFORT, calls: callCount, capped: !!overCap(), failed: runs.filter(x => !x).length, runs: runs.filter(Boolean) }
