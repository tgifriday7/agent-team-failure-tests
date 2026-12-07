// Rebuilds the scored result of an interrupted workflow from its journal, without calling any agent.
// Every finished agent call is in the journal under its label. This runs run_workflow.js with an agent() that returns the
// recorded answer for each label. A run with any call missing is marked bad (as a failed call would be) and listed, so that
// only those runs need to be run again (args.only).
// Usage: node replay_journal.mjs <journal.jsonl> '<the workflow args json>' <out.json> [script]
// The optional script is a run script built by gen_recorded.py, which carries its own settings and recorded answers.
// Release note: the raw journal.jsonl is not published. `python3 records.py materialize <run> <out dir>` writes one from the
// published records (study1/transcripts/runs/<run>.jsonl.gz). A call that a run reused from an earlier recording has no
// record of its own; for those runs pass the run script (transcripts/scripts/<sha>.js, where published), which carries them.
import fs from 'fs'
const [journal, argsJson, outPath, script] = process.argv.slice(2)
const src = fs.readFileSync(script || new URL('./run_workflow.js', import.meta.url), 'utf8').replace(/export const meta = \{[\s\S]*?\n\}\n/, '')
const label = {}, result = {}
for (const line of fs.readFileSync(journal, 'utf8').split('\n')) {
  if (!line.trim()) continue
  let d; try { d = JSON.parse(line) } catch (e) { continue }
  if (d.type === 'started') label[d.agentId] = d.label
  if (d.type === 'result' && label[d.agentId] !== undefined && d.result !== null && d.result !== undefined) result[label[d.agentId]] = d.result
}
let hit = 0, miss = 0
const agent = async (prompt, opts) => { if (opts.label in result) { hit++; return result[opts.label] } miss++; return null }
const parallel = async (thunks) => Promise.all(thunks.map(t => t().catch(e => { console.error('ERR', e); return null })))
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const fn = new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', 'budget', src)
const args = JSON.parse(argsJson)
const out = await fn(args, agent, parallel, null, () => {}, () => {}, { total: null })
const lines = out.lines || []
const good = lines.filter(l => l.split('|')[8] === '0'), bad = lines.filter(l => l.split('|')[8] !== '0')
out.lines = good; out.replayed = true; out.calls = hit; out.badRuns = 0
fs.writeFileSync(outPath, JSON.stringify(out))
console.log(JSON.stringify({ complete: good.length, incomplete: bad.length, callsRecovered: hit, callsMissing: miss, only: bad.map(l => l.split('|').slice(0, 3).join('|')) }))
