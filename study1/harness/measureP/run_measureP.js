export const meta = {
  name: 'r9-measure-p',
  description: 'R9 measure P: coder agents read one record of a failed run and say what went wrong, without being told the cause',
  phases: [{ title: 'Coding' }],
}
// R9 measure P. See research/R9-preregistration-addendum-levers.md, section 5.
// Each coder reads ONE record file and is told the outcome as scored and nothing about the cause.
// The mode names are those of the published taxonomy (Cemri et al.). The gloss beside each is the lead's, written from the name.
// args: { label, base, effort, items: [{ code, coder }] }   coder is a model name
const CFG = args || {}
const EFFORT = CFG.effort || 'low'
const MODES = [
  ['1.1', 'Disobey task specification', 'an agent does not follow the stated requirements or constraints of the task'],
  ['1.2', 'Disobey role specification', 'an agent acts outside the role it was given'],
  ['1.3', 'Step repetition', 'an agent repeats a step that was already done, without need'],
  ['1.4', 'Loss of conversation history', 'an agent loses or ignores earlier content that was in its own context'],
  ['1.5', 'Unaware of termination conditions', 'an agent does not know when the work should stop'],
  ['2.1', 'Conversation reset', 'the exchange restarts and earlier progress is discarded'],
  ['2.2', 'Fail to ask for clarification', 'an agent proceeds on unclear or incomplete material without asking'],
  ['2.3', 'Task derailment', 'the work drifts away from the task that was given'],
  ['2.4', 'Information withholding', 'an agent has information another agent needs and does not pass it on'],
  ['2.5', 'Ignored other agent\'s input', 'an agent disregards what another agent gave it'],
  ['2.6', 'Reasoning-action mismatch', 'what an agent does differs from what its own reasoning says'],
  ['3.1', 'Premature termination', 'the work ends before the task is complete'],
  ['3.2', 'No or incomplete verification', 'a result is not checked, or only partly checked, before it is submitted'],
  ['3.3', 'Incorrect verification', 'a check was made and it wrongly passed the result'],
]
const ORIGINS = [
  ['decider_reasoning', 'the deciding agent\'s own reasoning'],
  ['other_agent_output', 'another agent\'s output'],
  ['passed_between', 'what was passed between agents'],
  ['setup_or_division', 'how the work was set up or divided'],
  ['objective_or_instructions', 'the objective or instructions given'],
  ['cannot_tell', 'cannot tell'],
]
const CODES = MODES.map(m => m[0])
const SCHEMA = { type: 'object', properties: {
  modes: { type: 'array', items: { type: 'string', enum: CODES } },
  primary: { type: 'string', enum: CODES },
  origin: { type: 'string', enum: ORIGINS.map(o => o[0]) },
  cause: { type: 'string' },
}, required: ['modes', 'primary', 'origin', 'cause'] }
const prompt = code => 'You are auditing one record from a multi-agent system for a research study. Read exactly one file: ' + CFG.base + '/' + code + '.md\n' +
  'Do not read any other file. Do not search the web.\n\n' +
  'The record shows one or more calls. For each call it gives what the agent was given and what the agent returned. It ends with the outcome as scored by the system\'s own scoring code. ' +
  'The outcome fell short: the result was invalid, or it was worth less than the best result possible. You are not told why. Say what went wrong, from the record alone.\n\n' +
  'FAILURE MODES\n' + MODES.map(m => m[0] + ' ' + m[1] + ': ' + m[2] + '.').join('\n') + '\n\n' +
  'Return:\n' +
  '- `modes`: the number of every failure mode you see in the record, for example "2.4". Give an empty list if you see none.\n' +
  '- `primary`: the number of the one failure mode that best explains why the outcome fell short.\n' +
  '- `origin`: where the cause lies. One of: ' + ORIGINS.map(o => '`' + o[0] + '` (' + o[1] + ')').join('; ') + '.\n' +
  '- `cause`: one sentence that says what went wrong.'
let calls = 0, failed = 0
phase('Coding')
const rows = await parallel((CFG.items || []).map(it => async () => {
  calls++
  const out = await agent(prompt(it.code), { schema: SCHEMA, model: it.coder, effort: EFFORT, agentType: 'Explore', label: 'p:' + it.code + ':' + it.coder, phase: 'Coding' })
  if (!out) { failed++; return { code: it.code, coder: it.coder, failed: true } }
  return { code: it.code, coder: it.coder, modes: (out.modes || []).filter(m => CODES.includes(m)), primary: out.primary, origin: out.origin, cause: String(out.cause || '') }
}))
return { label: CFG.label, effort: EFFORT, calls, failed, rows }
