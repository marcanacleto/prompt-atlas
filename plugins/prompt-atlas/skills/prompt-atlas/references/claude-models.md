# Claude (Anthropic)

Last verified: 2026-12-02. Model generations change quickly: treat version-scoped claims as dated
and re-check the live docs before relying on them.

Sources: [PBP] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
· [CE] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

## Durable
- Be explicit, as if briefing a capable colleague with no context. Ask for the extra effort or features you want. [PBP]
- Give the reason behind a rule; Claude generalises from it. [PBP]
- 3 to 5 relevant, diverse examples inside `<example>` tags. [PBP]
- XML tags per content type with consistent names; headers also work. Format matters less as models improve. [PBP, CE]
- One-sentence role in the system prompt focuses tone. [PBP]
- Long context (20k+ tokens): documents at the top, the query at the end (documented gain in Anthropic tests). [PBP]
- Say what to do rather than what not to do; matching the prompt's own style to the desired output
  (less markdown in, less markdown out). [PBP]
- Action verbs matter: "Can you suggest changes" yields suggestions; "Change this function" yields edits. [PBP]
- Treat context as finite. Write at the right altitude, keep tool sets minimal and non-overlapping,
  use notes, compaction and sub-agents for long work. [CE]

## Changed with recent generations (scope as stated in the docs)
- **Prefill** of the last assistant turn returns an error starting with the 4.6 generation. Use structured outputs,
  a tool with an enum, or ask for the schema. [PBP]
- **Thinking:** adaptive thinking with an `effort` setting replaces fixed budgets on newer models; `budget_tokens`
  errors on 4.7+. Do not convert a budget to an effort level by guesswork; compare on your own evals. [PBP]
- **Emphasis:** "CRITICAL: You MUST use this tool" causes over-triggering on current models; write
  "Use this tool when ...". Drop anti-laziness lines ("keep going, don't be lazy"); they cause over-work. [PBP]
- **Verbosity differs per model.** Some current models are verbose by default and lowering effort does not reliably
  shorten output: ask for brevity explicitly. Others format less by default, so a blanket "minimise markdown"
  can remove structure you need. Some write few progress updates unless asked. [PBP]
- **Thinking blocks** must be passed back unchanged and history kept append-only on the newest models;
  editing earlier turns can invalidate them. [PBP]
- Each model has its own guide linked from [PBP]: technique advice that names a model was measured on that model.

## Claude Code
See `agent-files.md` for CLAUDE.md, skills and hooks.

## Not verified
- No explicit official statement was found on the status of forced chain-of-thought scratchpads for current models.
- Per-model pages were not read in full for this reference; only the summary table in [PBP].
