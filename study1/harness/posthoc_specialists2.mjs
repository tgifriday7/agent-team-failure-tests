// Measure I stage 2, post hoc (not registered): for each claim run, what the change in the owner's choice for one product was worth.
// For product p: the value of the final plan, minus the value of the final plan with p's option put back to what the owner's earlier plan had for p,
// as a share of the final plan's value (0 where the earlier choice is the same or worth more; 100 where putting it back makes the plan invalid).
// The generator and scorer are read from run_workflow.js as frozen for the run; no agent is called.
// Usage: node posthoc_specialists2.mjs <out.json> <result files...>
import fs from 'fs'
const src = fs.readFileSync(new URL('./run_workflow.js', import.meta.url), 'utf8')
const seg = src.slice(src.indexOf('const CFG = args || {}'), src.indexOf('// ---------------------------------------------------------------- selftest'))
const G = new Function('args', seg + '\nreturn { genTS, scoreTS }')({})
const [out, ...files] = process.argv.slice(2)
const rows = []
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'))
  for (const line of d.lines) {
    const x = line.split('|')
    if (x[1] !== 'ts_claim') continue
    const idx = Number(x[0].split('-')[1]), seed = Number(x[0].split('-s').pop()), inst = G.genTS(seed, idx), sc = inst.score
    const tc = x.find(s => s.startsWith('tc=')).slice(3).split('/')
    const plan0 = tc[2] === '0' ? [] : tc[2].split('.'), fin = tc[3] === '0' ? [] : tc[3].split('.')
    const v = cs => G.scoreTS(sc, { choices: cs }).raw
    const vf = v(fin)
    const worth = ['A', 'B', 'C'].map(p => {
      const back = fin.filter(k => k[0] !== p).concat(plan0.filter(k => k[0] === p))
      return vf > 0 ? Math.max(0, Math.round(100 * (vf - v(back)) / vf)) : 0
    })
    rows.push({ file: d.label, model: d.model, id: x[0].split('-')[1], worth, gain: Math.round(100 * (vf - v(plan0)) / sc.opt), final: Math.round(100 * vf / sc.opt) })
  }
}
fs.writeFileSync(out, JSON.stringify(rows))
console.log(rows.length, 'claim runs')
