# OpenAI (GPT and reasoning models)

Last verified: 2026-12-02. Model names and parameters below are as reported by the vendor docs on that date and
came through page summarisation; re-check the live docs before pinning production behaviour.

Sources: [PE] https://developers.openai.com/api/docs/guides/prompt-engineering
· [RB] https://developers.openai.com/api/docs/guides/reasoning-best-practices
· [SO] https://developers.openai.com/api/docs/guides/structured-outputs
· [FC] https://developers.openai.com/api/docs/guides/function-calling
· [LM] https://developers.openai.com/api/docs/guides/latest-model
· [G5] https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide

## Durable
- **Roles:** `developer` messages carry rules and business logic and outrank `user`; `user` carries inputs.
  The `instructions` parameter outranks user content for that response. [PE]
- Suggested developer-message layout: Identity, Instructions, Examples, Context (context last). [PE]
- Markdown headers and lists for structure, XML tags for content boundaries. Diverse few-shot examples. [PE]
- Pin production to a dated model snapshot and keep evals; behaviour shifts between snapshots. [PE]
- Prompt caching: reusable instructions and examples first, changing input last. [PE]
- **Reasoning vs GPT models:** a reasoning model is like a senior colleague given a goal; a non-reasoning GPT
  model is like a junior one who needs explicit steps. For reasoning models keep prompts simple,
  start zero-shot, state constraints and success criteria. [PE, RB]
- **Structured Outputs** (`json_schema`, `strict: true`) enforce the schema; JSON mode only guarantees valid JSON.
  Handle refusals and incomplete responses in code. Use function calling for tools, `text.format` for the reply shape. [SO]
- **Tool calling:** clear names and descriptions, say in the prompt when to use or skip each tool, keep the tool set small
  (the docs suggest well under 20 as a soft guide), enable `strict`. [FC]

## Newest generation notes (as stated 2026-12)
- The latest-model docs cover the GPT-6.2 family. Reported guidance: default style is more concise and direct,
  so revisit old "be concise" lines; final answers should be self-contained; for agentic work state the outcome,
  allow reasonable reversible assumptions, stop only for scope changes, blockers, user decisions or irreversible
  actions; ask the model to verify completeness before finishing. [LM]
- Reported migration points: `temperature`, `top_p` and logprob parameters are unsupported; tool calling needs the
  Responses API; put reusable instructions in a leading `developer` message (top-level `instructions` are appended
  after `input`, which hurts caching); keep history prefixes stable because edits can drop reasoning items. [LM]
- Start reasoning effort at `medium`; if you used `none` or `minimal` before, use `low`. [LM]
- Earlier-generation advice (GPT-5 guide: tool preambles, `verbosity`, minimal-reasoning tips) may not carry over. [G5]

## Outdated or conditional
- "Think step by step" or "explain your reasoning" is unnecessary and can hurt on reasoning models. [RB]
- Tool-use examples may hurt reasoning models; try zero-shot first. [FC]

## Not verified
- Whether `verbosity` is supported on the newest generation. Model naming varied across pages. Strict-mode schema limits.
