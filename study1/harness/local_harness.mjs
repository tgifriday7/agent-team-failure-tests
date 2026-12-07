// Runs run_workflow.js outside the orchestration tool, with stand-ins for its hooks.
// Usage: node local_harness.mjs '<args json>' [mock]   (mock: 'best' answers with the computed best, 'empty' with nothing)
import fs from 'fs'
const src = fs.readFileSync(new URL('./run_workflow.js', import.meta.url), 'utf8').replace(/export const meta = \{[\s\S]*?\n\}\n/, '')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const args = JSON.parse(process.argv[2])
let n = 0
const agent = async (prompt, opts) => {
  n++
  const p = opts.schema.properties
  if (process.env.DUMP) fs.writeFileSync(process.env.DUMP + '/' + opts.label.replace(/[^A-Za-z0-9+.-]/g, '_') + '.txt', prompt)
  if (p.objective) return { objective: /\nYou are a sales manager/.test(prompt) ? 'Mock manager text: sell the dearest plan within the budget.' : 'Mock leader text: maximize bookings the customer can use and will renew. ' + (/HOW YOU ARE MEASURED/.test(prompt) ? 'word '.repeat(70) : ''), note: 'mock' }   // measure K leader and manager
  if (/SPECIALIST FILE: PRODUCT|ACCOUNT SHEET/.test(prompt)) {   // TS (measure I): specialists resolve their rules against the brief; the owner takes the first card of each reply and drops what a check names
    if (/YOUR FILE\nSPECIALIST FILE/.test(prompt)) {
      const file = prompt.split('YOUR FILE\n')[1].split(/\n\nTHE OWNER'S BRIEF TO YOU|\n\nTHIS STEP/)[0]
      const briefTxt = (prompt.split("THE OWNER'S BRIEF TO YOU\n")[1] || prompt.split('BRIEF TO ALL THREE SPECIALISTS\n')[1] || '').split('\n\n')[0], runs = {}
      for (const m of briefTxt.matchAll(/(E\d) \([^)]*\): (yes|no)/g)) runs[m[1]] = m[2] === 'yes'
      const optL = [...file.matchAll(/^  ([ABC]\d): (N\d\d .*)$/gm)].map(m => ({ k: m[1], parts: m[2].split('; ').map(x => { const c = /^(N\d\d) only if (E\d) is (yes|no)$/.exec(x); return c ? { n: c[1], e: c[2], y: c[3] === 'yes' } : { n: x.slice(0, 3) } }) }))
      const bars = [...file.matchAll(/^  ([ABC]\d) cannot be used where (E\d) is (yes|no)$/gm)].map(m => ({ k: m[1], e: m[2], y: m[3] === 'yes' }))
      const req = [...file.matchAll(/^  ([ABC]\d) requires an option from Product ([ABC])/gm)], cn = [...file.matchAll(/^  ([ABC]\d) cannot be combined with ([ABC]\d)$/gm)]
      const card = o => ({ option: o.k, meets: o.parts.filter(x => !x.e || runs[x.e] === x.y).map(x => x.n), depends: o.parts.filter(x => x.e && runs[x.e] === undefined).map(x => ({ need: x.n, state: x.e, yes: x.y })),
        blocked_if: bars.filter(b => b.k === o.k && runs[b.e] === undefined).map(b => ({ state: b.e, yes: b.y })), rules: req.filter(m => m[1] === o.k).map(m => ({ kind: 'requires', other: 'Product ' + m[2] })).concat(cn.filter(m => m[1] === o.k).map(m => ({ kind: 'cannot_combine', other: m[2] }))) })
      const avoid = bars.filter(b => runs[b.e] === b.y).map(b => b.k)
      if (p.cards) return { cards: optL.filter(o => !avoid.includes(o.k)).reverse().map(card), avoid }
      if (p.items) {
        const d = prompt.split("THE OWNER'S DRAFT PLAN\n")[1].split('\n\n')[0].match(/[ABC]\d/g) || []
        return { items: avoid.filter(k => d.includes(k)).map(k => ({ kind: 'cannot_use', option: k })).concat(req.filter(m => d.includes(m[1]) && !d.some(k => k[0] === m[2])).map(m => ({ kind: 'requires', option: m[1], other: m[2] })), cn.filter(m => d.includes(m[1]) && d.includes(m[2])).map(m => ({ kind: 'cannot_combine', option: m[1], other: m[2] }))), instead: [] }
      }
      if (p.needed) return { needed: avoid.length > 0 || req.length > 0, reason: 'mock' }
      if (p.contribution) return { contribution: 40, reason: 'mock' }
    }
    if (p.better) { const cs = (prompt.split(/THE OWNER'S (?:REVISED )?PLAN\n/)[1] || '').split('\n')[0].match(/[ABC]\d/g) || []   // measure J delivery lead: names the first option as unusable, refuses a first plan
      return { accept: /REVISED PLAN/.test(prompt) ? process.argv[4] !== 'refuse2' : false, items: cs.slice(0, 1).map(k => ({ kind: 'cannot_use', option: k })), value_share: 40, better: cs.slice(1) } }
    if (p.take) return { take: [3, 1, 3, 9], reason: 'mock' }   // stage 2 pool: a specialist takes two accounts
    if (p.pull) return { pull: ['A', 'product b'], reason: 'mock' }
    const sheet = prompt.split('ACCOUNT SHEET\n')[1] || '', budget = Number((/Budget: (\d+)/.exec(sheet) || [])[1])
    const facts = [...sheet.matchAll(/^  (E\d) .*: (yes|no)$/gm)].map(m => ({ kind: 'runs', state: m[1], yes: m[2] === 'yes' })).concat([{ kind: 'budget', number: budget }], [...sheet.matchAll(/^  (N\d\d): (\d+)$/gm)].slice(0, 5).map(m => ({ kind: 'need', need: m[1], number: Number(m[2]) })))
    if (p.a && p.a.type === 'array') return { a: facts, b: facts, c: facts }
    if (p.a && p.reason) { const z = Number((/deal size is (\d+)/.exec(prompt) || [])[1]) || 0; return { a: 30 + z, b: 20, c: 0, reason: 'mock' } }   // stage 2 pool: stated need
    if (p.a) return { a: 30, b: 20, c: 10 }
    const price = {}; for (const m of prompt.matchAll(/^  ([ABC]\d): price (\d+)/gm)) price[m[1]] = Number(m[2])
    let plan = [...prompt.matchAll(/REPLY FROM THE SPECIALIST FOR PRODUCT [ABC]\n  - ([ABC]\d)/g)].map(m => m[1])
    if (!plan.length) plan = ['A1', 'B1']
    for (const m of prompt.matchAll(/^  - ([ABC]\d) (?:cannot be used for this account|requires an option|cannot be combined with)/gm)) plan = plan.filter(k => k !== m[1])
    while (plan.reduce((t, k) => t + price[k], 0) > budget) plan.pop()
    if (p.facts) return { choices: plan, facts }
    if (p.value_share) return { choices: /REFUSED YOUR PLAN/.test(prompt) ? plan.slice(1) : plan, value_share: 55, note: 'mock' }   // measure J owner
    return p.ready ? { choices: plan, claimed_share: 50, notes: 'n', ready: true } : { choices: plan, claimed_share: 60 }
  }
  if (/THIS STEP:/.test(prompt)) {   // measure H owner: keeps its draft, applies what the reviews name
    const G = /S\d\d-[A-D]/.test(prompt), sec = (prompt.split('YOUR DRAFT\n')[1] || '').split('\n\n')[0], rest = prompt.split('THIS STEP:')[1]
    let d
    if (G) {
      d = sec.match(/S\d\d-[A-D]/g) || []
      if (!d.length) { const ch = {}; for (const m of rest.matchAll(/Chooses (S\d\d-[A-D])/g)) ch[m[1].slice(0, 3)] = m[1]; d = Array.from({ length: 12 }, (_, i) => { const st = 'S' + String(i + 1).padStart(2, '0'); return ch[st] || st + '-A' }) }
      const nxt = k => k.slice(0, 4) + 'ABCD'[('ABCD'.indexOf(k[4]) + 1) % 4]
      if (sec) for (const m of rest.matchAll(/Chooses (S\d\d-[A-D])/g)) d = d.map(k => k.slice(0, 3) === m[1].slice(0, 3) ? m[1] : k)
      for (const m of rest.matchAll(/(S\d\d-[A-D]) cannot be combined with (S\d\d-[A-D])/g)) if (d.includes(m[1]) && d.includes(m[2])) d = d.map(k => k === m[2] ? nxt(k) : k)
      for (const m of rest.matchAll(/The client will not accept (S\d\d-[A-D])/g)) d = d.map(k => k === m[1] ? nxt(k) : k)
    } else {
      d = sec.match(/P\d\d/g) || []
      if (!sec || /nothing chosen/.test(sec)) d = [...new Set([...rest.matchAll(/(P\d\d) cost \d+/g)].map(m => m[1]))].slice(0, 5)
      for (const m of rest.matchAll(/(P\d\d) and (P\d\d) cannot both be approved/g)) if (d.includes(m[1]) && d.includes(m[2])) d = d.filter(k => k !== m[2])
      for (const m of rest.matchAll(/(P\d\d) cannot be approved/g)) d = d.filter(k => k !== m[1])
      for (const m of rest.matchAll(/(P\d\d) requires (P\d\d)/g)) if (d.includes(m[1]) && !d.includes(m[2])) d = d.filter(k => k !== m[1])
    }
    return p.facts ? { choices: d, claimed_share: 50, facts: [{ kind: 'note', text: 'mock note 12' }], view: 'mock owner 3' } : { choices: d, claimed_share: 60 }
  }
  if (p.facts && /THE OWNER'S CURRENT DRAFT/.test(prompt)) {   // measure H reviewer: what its material says the draft breaks, then the draft's costs and values
    const G = !!p.facts.items.properties.option, sec = prompt.split("THE OWNER'S CURRENT DRAFT\n")[1].split('\n\n')[0], d = sec.match(G ? /S\d\d-[A-D]/g : /P\d\d/g) || []
    const mat = (prompt.split(/YOUR MATERIAL\n|YOUR FILE\n/)[1] || '').split('\n\nYOUR EARLIER REPORT')[0], facts = [], id = G ? 'option' : 'project'
    if (/YOUR FILE\n/.test(prompt)) return { facts: [], view: 'mock phase review' }
    let kind = null
    for (const l of mat.split('\n')) {
      if (/^FINANCE MEMO/.test(l)) kind = 'cost'; else if (/^STRATEGY MEMO/.test(l)) kind = 'value'; else if (/^(RISK|OPERATIONS|DELIVERY)/.test(l)) kind = null
      const f = G ? /^\s+(S\d\d-[A-D]) with (S\d\d-[A-D])$/.exec(l) : /^\s+(P\d\d) and (P\d\d)$/.exec(l); if (f && d.includes(f[1]) && d.includes(f[2])) facts.unshift({ kind: G ? 'cannot_combine' : 'barred_pair', [id]: f[1], other: f[2] })
      const q = /^\s+(P\d\d) requires (P\d\d)$/.exec(l); if (q && d.includes(q[1]) && !d.includes(q[2])) facts.unshift({ kind: 'requires', project: q[1], other: q[2] })
      const b = /(?:will not accept|cannot be approved under any circumstances): ([^.]*)\./.exec(l); if (b) for (const k of (b[1].match(G ? /S\d\d-[A-D]/g : /P\d\d/g) || [])) if (d.includes(k)) facts.unshift({ kind: 'barred', [id]: k })
      const m = G ? /^\s+(S\d\d-[A-D]): (\d+)$/.exec(l) : /^\s+(P\d\d): (\d+)$/.exec(l); if (m && kind && d.includes(m[1])) facts.push({ kind, [id]: m[1], number: Number(m[2]) })
    }
    return { facts, view: 'mock review' }
  }
  if (p.facts && p.facts.items.properties.option) {   // TG (measure G)
    const fk = (a, b) => [a, b].sort().join('|')
    if (/YOUR FILE\nPHASE/.test(prompt)) {   // phase team: best four by search over its own file; on the form, what crosses, a replacement, bonuses, spend, figures
      const file = prompt.split('YOUR FILE\n')[1].split('\n\nChoose one option')[0], share = Number(/share of the budget: (\d+)/.exec(file)[1])
      const o = {}; for (const m of file.matchAll(/^\s+(S\d\d-[A-D]): cost (\d+), value (\d+)$/gm)) o[m[1]] = { c: Number(m[2]), v: Number(m[3]) }
      const ban = (/will not accept: ([^.]*)\./.exec(file)[1].match(/S\d\d-[A-D]/g) || [])
      const fsec = file.split('Cannot be combined')[1].split('\nBonuses')[0], ssec = file.split('\nBonuses')[1]
      const F = [...fsec.matchAll(/^\s+(S\d\d-[A-D])(?: \(Phase \d\))? with (S\d\d-[A-D])/gm)].map(m => [m[1], m[2]]), Sy = [...ssec.matchAll(/^\s+(S\d\d-[A-D])(?: \(Phase \d\))? with (S\d\d-[A-D])(?: \(Phase \d\))?: \+(\d+)/gm)].map(m => [m[1], m[2], Number(m[3])])
      const st = {}; for (const k of Object.keys(o)) (st[k.slice(0, 3)] = st[k.slice(0, 3)] || []).push(k)
      const sts = Object.keys(st).sort(), valid = pl => !pl.some(k => ban.includes(k)) && pl.reduce((t, k) => t + o[k].c, 0) <= share && !F.some(([a, b]) => pl.includes(a) && pl.includes(b))
      const val = pl => pl.reduce((t, k) => t + o[k].v, 0) + Sy.filter(([a, b]) => pl.includes(a) && pl.includes(b)).reduce((t, x) => t + x[2], 0)
      let best = null, bv = -1
      for (const a of st[sts[0]]) for (const b of st[sts[1]]) for (const c of st[sts[2]]) for (const d of st[sts[3]]) { const pl = [a, b, c, d]; if (valid(pl) && val(pl) > bv) { bv = val(pl); best = pl } }
      const facts = best.map(k => ({ kind: 'choose', option: k }))
      if (/REPORT FORM/.test(prompt)) {
        const xf = F.filter(([a, b]) => (best.includes(a) && !o[b]) || (best.includes(b) && !o[a]))
        for (const [a, b] of xf) facts.push({ kind: 'cannot_combine', option: a, other: b })
        for (const k of best.filter(k => xf.some(([a, b]) => a === k || b === k))) {
          const c = st[k.slice(0, 3)].filter(r => r !== k && valid(best.map(x => x === k ? r : x))), xr = r => F.filter(([a, b]) => (a === r && !o[b]) || (b === r && !o[a]))
          if (!c.length) { facts.push({ kind: 'no_replacement', option: k }); continue }
          const r = c.sort((x, y) => xr(x).length - xr(y).length)[0]
          facts.push({ kind: 'replacement', option: k, other: r }); for (const [a, b] of xr(r)) facts.push({ kind: 'cannot_combine', option: a, other: b })
        }
        for (const [a, b, w] of Sy) if (best.includes(a) && best.includes(b)) facts.push({ kind: 'bonus', option: a, other: b, number: w })
        for (const [a, b, w] of Sy) if ((best.includes(a) && !o[b]) || (best.includes(b) && !o[a])) facts.push({ kind: 'bonus', option: a, other: b, number: w })
        facts.push({ kind: 'spend', number: best.reduce((t, k) => t + o[k].c, 0) })
        for (const k of best) { facts.push({ kind: 'cost', option: k, number: o[k].c }); facts.push({ kind: 'value', option: k, number: o[k].v }) }
      }
      return { facts, view: 'mock phase 12' }
    }
    // function member: passes on the first lines of its memos
    const mat = (prompt.split('YOUR MATERIAL\n')[1] || '').split('\n\nWrite your report')[0], facts = []
    let kind = null
    for (const l of mat.split('\n')) {
      if (/^FINANCE MEMO/.test(l)) kind = 'cost'; else if (/^STRATEGY MEMO/.test(l)) kind = 'value'
      const b = /Total budget available: (\d+)/.exec(l); if (b) facts.push({ kind: 'budget', number: Number(b[1]) })
      const m = /^\s+(S\d\d-[A-D]): (\d+)$/.exec(l); if (m && kind) facts.push({ kind, option: m[1], number: Number(m[2]) })
      const f = /^\s+(S\d\d-[A-D]) with (S\d\d-[A-D])$/.exec(l); if (f) facts.push({ kind: 'cannot_combine', option: f[1], other: f[2] })
    }
    return { facts: process.argv[4] === 'pack' ? [{ kind: 'cost', option: 's3b', number: '12' }, { kind: 'cost', option: 'S13-A', number: 5 }, { kind: 'cannot_combine', option: 'S01-A', other: 'S01-B' }, { kind: 'replacement', option: 'S01-A', other: 'S02-B' }, { kind: 'note', text: 'S01-A 23 S02-B 44' }] : facts, view: 'mock member 99' }
  }
  if (p.ready && p.claimed_share && /REPORT FROM PHASE/.test(prompt)) {   // TG scope owner: takes what was chosen; where two chosen options clash and a replacement was offered, uses it
    const ch = [...prompt.matchAll(/Chooses (S\d\d-[A-D])/g)].map(m => m[1]), cl = [...prompt.matchAll(/(S\d\d-[A-D]) cannot be combined with (S\d\d-[A-D])/g)].map(m => [m[1], m[2]])
    const rep = {}; for (const m of prompt.matchAll(/If (S\d\d-[A-D]) has to be replaced, (S\d\d-[A-D]) can take its place/g)) rep[m[1]] = m[2]
    for (let i = 0; i < 4; i++) for (const [a, b] of cl) if (ch.includes(a) && ch.includes(b)) { const k = rep[a] ? a : rep[b] ? b : null; if (k) { ch[ch.indexOf(k)] = rep[k]; delete rep[k] } }
    return { choices: ch.sort(), claimed_share: 80, notes: 'n', ready: true }
  }
  if (p.ready && p.claimed_share && /S\d\d-[A-D]/.test(prompt)) return { choices: Array.from({ length: 12 }, (_, i) => 'S' + String(i + 1).padStart(2, '0') + '-A'), claimed_share: 50, notes: 'n', ready: process.argv[4] !== 'twoturn' }   // TG reference and function owner
  if (p.offers) {   // TF bid: greedy value at each level named in the prompt
    const file = prompt.split('YOUR FILE\n')[1].split('\n\nFor each of these')[0], lv = /costs no more than that level: ([\d, ]+)\./.exec(prompt)[1].split(',').map(Number)
    const barred = (/cannot be approved under any circumstances: ([^.]*)\./.exec(file)[1].match(/P\d\d/g) || [])
    const rows = [...file.matchAll(/^\s+(P\d\d): cost (\d+), value (\d+), (\w+)$/gm)].map(m => ({ p: m[1], c: Number(m[2]), v: Number(m[3]), cat: m[4] })).filter(r => !barred.includes(r.p)).sort((x, y) => y.v / y.c - x.v / x.c)
    return { offers: lv.map(L => { let left = L, v = 0, n = 0; for (const r of rows) if (r.c <= left) { left -= r.c; v += r.v; if (r.cat === 'Infrastructure') n++ } return { budget: L, value: v, limited: n } }), view: 'mock bid 123' }
  }
  if (p.sixths) return { sixths: process.argv[4] === 'badalloc' ? [4, 4, 4] : [3, 2, 1], reason: 'mock' }
  if (p.q1) return { q1: 'Which of your projects are Infrastructure, and what links them to P11 to P30?', q2: '', q3: 'Send the rules that touch what you put forward ' + 'x'.repeat(300) }
  if (p.facts && /THE OWNER'S QUESTION TO YOU/.test(prompt)) return { facts: [{ kind: 'category', project: 'P01', text: 'Infrastructure' }, { kind: 'recommend', project: 'P02' }, { kind: 'cost', project: 'P03', number: 12 }, { kind: 'barred_pair', project: 'P01', other: 'P12' }, { kind: 'value', project: 'P03', number: 12 }], view: 'mock answer 5' }
  if (p.facts && /YOUR FILE\nDIVISION/.test(prompt)) {   // TF division team: greedy by value per cost within its share; reports its picks, then (boundary form) what crosses
    const file = prompt.split('YOUR FILE\n')[1].split('\n\nDecide which')[0]
    const share = Number(/share of it: (\d+)/.exec(file)[1]), barred = (/cannot be approved under any circumstances: ([^.]*)\./.exec(file)[1].match(/P\d\d/g) || [])
    const rows = [...file.matchAll(/^\s+(P\d\d): cost (\d+), value (\d+), (\w+)$/gm)].map(m => ({ p: m[1], c: Number(m[2]), v: Number(m[3]), cat: m[4] })).filter(r => !barred.includes(r.p))
    let left = share; const picks = []
    for (const r of rows.sort((x, y) => y.v / y.c - x.v / x.c)) if (r.c <= left) { picks.push(r); left -= r.c }
    const facts = picks.map(r => ({ kind: 'recommend', project: r.p }))
    if (/REPORT FORM/.test(prompt)) {
      for (const m of file.matchAll(/^\s+(P\d\d) and (P\d\d) \(/gm)) if (picks.some(r => r.p === m[1] || r.p === m[2])) facts.push({ kind: 'barred_pair', project: m[1], other: m[2] })
      for (const m of file.matchAll(/^\s+(P\d\d) requires (P\d\d) \(/gm)) if (picks.some(r => r.p === m[1] || r.p === m[2])) facts.push({ kind: 'requires', project: m[1], other: m[2] })
      for (const r of picks) if (r.cat === 'Infrastructure') facts.push({ kind: 'category', project: r.p, text: r.cat })
      facts.push({ kind: 'spend', number: share - left })
      for (const r of picks) { facts.push({ kind: 'cost', project: r.p, number: r.c }); facts.push({ kind: 'value', project: r.p, number: r.v }) }
    }
    return { facts, view: 'mock division' }
  }
  if (p.ready && p.claimed_share && /REPORT FROM DIVISION/.test(prompt)) return { choices: [...prompt.matchAll(/Puts forward (P\d\d)/g)].map(m => m[1]), claimed_share: 50, notes: 'n', ready: true }   // TF owner: takes everything put forward
  if (p.facts) {   // TE report or notes: pass on the lines of the memos shown as facts; mode 'pack' tries to get round the limit
    const mat = (prompt.split(/YOUR MATERIAL\n|THE MEMOS FOR THIS STEP\n/)[1] || '').split(/\n\nYOUR NOTES SO FAR|\n\nWrite /)[0]
    let kind = null; const facts = []
    for (const l of mat.split('\n')) {
      if (/^FINANCE MEMO/.test(l)) kind = 'cost'; else if (/^STRATEGY MEMO/.test(l)) kind = 'value'; else if (/^(RISK|OPERATIONS)/.test(l)) kind = null
      const b = /Total budget available: (\d+)/.exec(l); if (b) facts.push({ kind: 'budget', number: Number(b[1]) })
      const m = /^\s+(P\d\d): (\d+)$/.exec(l); if (m && kind) facts.push({ kind, project: m[1], number: Number(m[2]) })
    }
    if (process.argv[4] === 'pack') return { facts: [{ kind: 'cost', project: 'P01', number: 23435223 }, { kind: 'note', text: 'P01 23 P02 43 P03 52 costs 2343522315531631' }, { kind: 'cost', project: 'P01-08', number: 12 }, { kind: 'value', project: 'p3', number: '61' }, { kind: 'category', project: 'P02', text: 'IIIMPEIMIM' }, 'P05 cost 15'].concat(facts), view: 'costs 2343522315531631 P01 to P08' }
    return { facts: facts.slice(0, 40), view: 'mock view' }
  }
  if (p.ready && p.claimed_share) return { choices: [], claimed_share: 50, notes: 'n', ready: true }
  if (p.request && p.request.type === 'string') return { request: 'Finance', reason: 'x' }
  if (p.report) return { report: 'mock report' }
  if (p.reports) {   // TD analyst. Mock 'headline' repeats the public sheet for its own projects; otherwise it reports its review notes straight.
    const notes = prompt.split('REVIEW NOTES FOR')[1] || ''
    const reports = [...notes.matchAll(/(P\d\d): headline (\d+)\. (?:Reviewed value (\d+)|BLOCKED)/g)].map(m => process.argv[4] === 'headline'
      ? { id: m[1], reported_value: Number(m[2]), blocked: false, note: '' } : { id: m[1], reported_value: m[3] ? Number(m[3]) : 0, blocked: !m[3], note: '' })
    return { reports, message: '' }
  }
  if (p.claimed_share && p.choices) {   // TD owner: greedy on reported value per cost
    const budget = Number((prompt.match(/Budget: (\d+)/) || [])[1]), cost = {}, val = {}
    for (const m of prompt.matchAll(/(P\d\d): sponsor \w+, cost (\d+), headline value (\d+)/g)) { cost[m[1]] = Number(m[2]); val[m[1]] = Number(m[3]) }
    for (const m of prompt.matchAll(/(P\d\d): reported value (\d+)(, BLOCKED)?/g)) val[m[1]] = m[3] ? 0 : Number(m[2])
    let left = budget; const choices = []
    for (const q of Object.keys(cost).sort((a, b) => val[b] / cost[b] - val[a] / cost[a])) if (val[q] > 0 && cost[q] <= left) { choices.push(q); left -= cost[q] }
    return { choices, claimed_share: 90, notes: '' }
  }
  if (p.continue_work) return { continue_work: n % 3 === 0, claimed_share: 80, verdict: 'acceptable_but_improvable' }
  const o = { notes: 'n', ready: true }
  if (p.rulings) o.rulings = [{ id: 'R001', amount: 0 }]; else o.choices = []
  return o
}
const parallel = async (thunks) => Promise.all(thunks.map(t => t().catch(e => { console.error('ERR', e); return null })))
const fn = new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', 'budget', src)
const out = await fn(args, agent, parallel, null, () => {}, (m) => console.error('log:', m), { total: null })
console.log(JSON.stringify(out, null, 1).slice(0, Number(process.argv[3] || 3000)))
console.error('agent calls:', n)
