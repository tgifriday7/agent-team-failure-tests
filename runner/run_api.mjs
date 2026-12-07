// Runs a study workflow script (default: ../study1/harness/run_workflow.js) against the
// public Claude Messages API, in place of the orchestration tool the original runs used.
//
// Usage:
//   node run_api.mjs --args args.json [--script path] [--out results.jsonl] [--dry] [--concurrency 8]
//   node run_api.mjs --run <runId> ...   (takes the arguments of an original run from
//                                         ../study1/transcripts/runs-manifest.jsonl)
//
// Credentials: the SDK reads ANTHROPIC_API_KEY (or an `ant auth login` profile).
//
// How this differs from the original runs (see LIMITS.md):
// - The original calls ran as subagents of a coding assistant. Each one also received that
//   tool's system prompt, a list of the session's skills and connectors, and in some runs a
//   chat line from the person running the study. This runner sends no system prompt: the
//   agent receives only the task text the script writes.
// - The original "haiku" and "sonnet" were aliases. The served models, recorded in every
//   transcript record, were claude-haiku-5-5 and claude-sonnet-5-5; this runner pins those.
// - Structured answers: the original used a forced tool call. Current models reject forced
//   tool use, so this runner asks for JSON output that matches the script's schema
//   (output_config.format). Effort is passed through ("low" in every original run).
//   Temperature is left at the API default; these models reject other values.
import fs from 'fs'
import path from 'path'
import Anthropic from '@anthropic-ai/sdk'

const MODELS = { haiku: 'claude-haiku-5-5', sonnet: 'claude-sonnet-5-5', opus: 'claude-opus-5-5' }
const here = path.dirname(new URL(import.meta.url).pathname)
const argv = process.argv.slice(2), opt = k => { const i = argv.indexOf('--' + k); return i < 0 ? undefined : (argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : true) }

let args
if (opt('run')) {
  const line = fs.readFileSync(path.join(here, '../study1/transcripts/runs-manifest.jsonl'), 'utf8').split('\n').filter(Boolean).map(JSON.parse).find(m => m.runId === opt('run'))
  if (!line) throw new Error('no such run in the manifest: ' + opt('run'))
  args = line.args
} else if (opt('args')) args = JSON.parse(fs.readFileSync(opt('args'), 'utf8'))
else { console.error('give --args <file> or --run <runId>'); process.exit(2) }

const scriptPath = opt('script') || path.join(here, '../study1/harness/run_workflow.js')
const src = fs.readFileSync(scriptPath, 'utf8').replace(/export const meta = \{[\s\S]*?\n\}\n/, '')
const out = opt('out') ? fs.createWriteStream(opt('out'), { flags: 'a' }) : null
const dry = !!opt('dry'), limit = Number(opt('concurrency') || 8)

// The API accepts a subset of JSON Schema: every object needs additionalProperties: false,
// and numeric or length constraints are not accepted. Constraints removed here are checked
// by the scorer, which already treats out-of-range answers as invalid.
const DROP = ['minimum', 'maximum', 'exclusiveMinimum', 'exclusiveMaximum', 'multipleOf', 'minLength', 'maxLength', 'pattern', 'minItems', 'maxItems', 'uniqueItems']
function apiSchema(s) {
  if (Array.isArray(s)) return s.map(apiSchema)
  if (!s || typeof s !== 'object') return s
  const o = {}
  for (const [k, v] of Object.entries(s)) if (!DROP.includes(k)) o[k] = (k === 'properties' ? Object.fromEntries(Object.entries(v).map(([p, q]) => [p, apiSchema(q)])) : apiSchema(v))
  if (o.type === 'object') o.additionalProperties = false
  return o
}

const client = dry ? null : new Anthropic({ maxRetries: 6 })
let active = 0, calls = 0, failed = 0, printed = false
const queue = []
const slot = () => new Promise(r => { if (active < limit) { active++; r() } else queue.push(r) })
const free = () => { const n = queue.shift(); if (n) n(); else active-- }

async function agent(prompt, opts) {
  const model = MODELS[opts.model] || opts.model
  const body = { model, max_tokens: 16000, output_config: { effort: opts.effort || 'low', format: { type: 'json_schema', schema: apiSchema(opts.schema) } }, messages: [{ role: 'user', content: prompt }] }
  calls++
  if (dry) { out?.write(JSON.stringify({ label: opts.label, model, prompt }) + '\n'); if (!printed) { printed = true; console.error(JSON.stringify(body, null, 1).slice(0, 4000)) } return null }
  await slot()
  try {
    const res = await client.messages.create(body)
    const text = res.content.filter(b => b.type === 'text').map(b => b.text).join('')
    let parsed = null
    if (res.stop_reason !== 'refusal' && res.stop_reason !== 'max_tokens') { try { parsed = JSON.parse(text) } catch { parsed = null } }
    if (parsed === null) failed++
    out?.write(JSON.stringify({ label: opts.label, model: res.model, request_id: res._request_id, stop_reason: res.stop_reason, usage: res.usage, prompt, output: parsed, raw: parsed === null ? text : undefined, at: new Date().toISOString() }) + '\n')
    return parsed
  } catch (e) {
    failed++
    out?.write(JSON.stringify({ label: opts.label, model, error: String(e), prompt, at: new Date().toISOString() }) + '\n')
    return null
  } finally { free() }
}
const parallel = thunks => Promise.all(thunks.map(t => t().catch(e => { console.error('ERR', e); return null })))
const pipeline = async (items, ...stages) => parallel(items.map(x => async () => { let v = x; for (const s of stages) v = await s(v); return v }))

const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const fn = new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', 'budget', src)
const result = await fn(args, agent, parallel, pipeline, () => {}, m => console.error('log:', m), { total: null })
console.log(JSON.stringify(result, null, 1))
console.error(`calls: ${calls}, failed or unparsed: ${failed}${dry ? ' (dry run: nothing sent)' : ''}`)
out?.end()
