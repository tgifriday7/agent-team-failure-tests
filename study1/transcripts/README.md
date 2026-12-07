# Transcripts

Every agent call in the published runs of study 1, extracted from the orchestration tool's session records.

- `runs/<runId>.jsonl.gz`: one JSON record per agent call.
  - `run`, `call`: workflow run id and the call's id.
  - `label`: the harness's tag for the call (`<instance>:<form>:<condition>:<step>`), which the analysis scripts use to join calls to scored results.
  - `model_requested`: the alias the script asked for (`haiku` or `sonnet`). `model_served`: the model that answered.
  - `date`: the day the call ran.
  - `relayed_request`: true when the launching tool placed a line from the owner's chat at the head of the call's input (see `LIMITS.md`). The line itself is not published.
  - `task`: the task text exactly as the agent received it, with the orchestration tool's wrapper removed.
  - `turns`: what followed, in order: `text` (visible text), `tool` and `input` (a tool call; the structured answer is the `StructuredOutput` call's input), `tool_result` (cut at 4,000 characters), and `harness` (a message from the orchestration tool, such as a request to retry a malformed answer).
- `runs-manifest.jsonl`: one line per workflow run: `runId`, `timestamp`, `workflowName`, `args` (the arguments the script ran with), `result` (the script's scored output lines), `agentCount`, `durationMs`, `totalTokens`, and `script_sha`.
- `scripts/<sha>.js`: the exact workflow script each run executed. The script changed as tests were added; `script_sha` in the manifest names the version a run used.

Not included: the system prompt, skill listing and connector instructions the orchestration tool added to every call, thinking blocks (returned empty), the owner's relayed chat lines, and the 8 runs of the case audit. Calls that returned nothing are kept with empty `turns`.
