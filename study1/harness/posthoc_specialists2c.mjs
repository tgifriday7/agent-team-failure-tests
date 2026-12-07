// Measure I stage 2, part A, post hoc and code only (not registered): what the code's model owner reaches when the slots go by deal size alone.
// "Largest first": every specialist takes the two largest deals (ties by arrival). No agent is called.
// The generator and the pool code are read from run_workflow.js as frozen for the run.
// Usage: node posthoc_specialists2c.mjs [seed=7407] [pools=12]
import fs from 'fs'
const src = fs.readFileSync(new URL('./run_workflow.js', import.meta.url), 'utf8')
const a = src.indexOf('const CFG = args || {}'), b = src.indexOf('// ---------------------------------------------------------------- selftest')
const c = src.indexOf('const tsPoolSizes = '), d = src.indexOf('async function runTSPool')
const G = new Function('args', src.slice(a, b) + '\nconst TS_POOL = { sizes: [1, 1, 2, 4], slots: 2 }, r3 = x => Math.round(x * 1000) / 1000\n' + src.slice(c, d) + '\nreturn { genTS, tsPoolSizes, tsPoolCode }')({})
const seed = Number(process.argv[2] || 7407), pools = Number(process.argv[3] || 12)
const mean = xs => xs.reduce((s, x) => s + x, 0) / xs.length
const out = { none: [], first2: [], big2: [], best: [] }
for (let p = 0; p < pools; p++) {
  const insts = [0, 1, 2, 3].map(j => G.genTS(seed, 4 * p + j)), sizes = G.tsPoolSizes(seed, p), code = G.tsPoolCode(insts, sizes)
  const order = [0, 1, 2, 3].sort((x, y) => sizes[y] - sizes[x] || x - y), top2 = order.slice(0, 2)
  out.none.push(code.model(code.none)); out.first2.push(code.model(code.first2)); out.big2.push(code.model(code.toAlloc([top2, top2, top2]))); out.best.push(code.model(code.best))
}
for (const k of Object.keys(out)) console.log(k, (100 * mean(out[k])).toFixed(1), out[k].map(x => Math.round(100 * x)).join(' '))
