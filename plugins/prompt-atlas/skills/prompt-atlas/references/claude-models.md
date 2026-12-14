# Claude (Anthropic)

Last verified: 2026-12-02. Model generations change quickly: treat version-scoped claims as dated
and re-check the live docs before relying on them.

Sources: [PBP] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
· [CE] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
· Per-model guides, same base URL `.../prompt-engineering/`: [O55] `prompting-claude-opus-5-5`,
[S55] `prompting-claude-sonnet-5-5`, [H55] `prompting-claude-haiku-5-5`, [F52] `prompting-claude-fable-5-2`

Models covered by [PBP] on the verification date: Fable 5.2 / 5.1 / 5 and Mythos 5.2 / 5.1 / 5, Opus 5.5 / 5 / 4.8 /
4.7 / 4.6, Sonnet 5.5 / 5 / 4.6, Haiku 5.5 / 4.5. Each has its own guide linked from [PBP]; advice that names a model
was measured on that model. If the target is not in this list, say "verify against vendor docs".

## Lifecycle status on 2026-12-02
Sources: [MO] https://platform.claude.com/docs/en/about-claude/models/overview
· [MD] https://platform.claude.com/docs/en/about-claude/model-deprecations
- **Latest:** Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5. [MO]
- **Active:** Fable 5.1 / 5, Opus 5 / 4.8 / 4.7 / 4.6, Sonnet 5 / 4.6, Haiku 4.5. [MD]
- **Limited availability:** Mythos 5.2 / 5.1 / 5 are active but only for organisations verified through Anthropic's
  programs; do not target them in prompts for general use. [MO]
- **Deprecated:** Opus 4.5 (retires 2027-01-22), Mythos Preview. **Retired** (API returns 404): Sonnet 4.5 on
  Anthropic platforms (2026-11-30), Opus 4.1, Opus 4, Sonnet 4 and older. [MD]
- When porting to or from a deprecated or retired model, say so and suggest the replacement the docs name. Status
  changes often: re-check [MD] before relying on this list.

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

## API mechanics that changed (scope as stated in the docs)
- **Prefill** of the last assistant turn returns an error from the 4.6 generation onward (earlier models still accept
  it). Use structured outputs, system-prompt instructions, or move the continuation into the user turn. [PBP]
- **`budget_tokens`** returns an error on 4.7 and later, including Haiku 5.5; deprecated on Opus 4.6 / Sonnet 4.6. [PBP, H55]
- **Thinking and effort:** adaptive thinking with an `effort` level (low to max) is the control on 4.6+. On Fable 5.x,
  Mythos 5.x and Opus 5.5 thinking is always on; Haiku 5.5 has it on by default. Disabling it is model-specific:
  Opus 5.5 rejects it; Haiku 5.5 allows it only at low to high; Sonnet 5.5 uses a `between_tools` minimum at high or
  below. Thinking counts toward `max_tokens`. [PBP, O55, H55, S55]
- **Default effort differs:** Opus 5.5 medium, Opus 5 high, Sonnet 5.5 high, Haiku 5.5 medium, Fable 5.2 high. The
  same level name does not mean the same amount of thinking across models or versions. [O55, S55, H55, F52]
- **Thinking blocks** (including progress-update blocks on 5.x) must be passed back unchanged; keep history
  append-only. Editing earlier turns, the system prompt or tools can break preserved thinking. [PBP, F52]

## Prompting that changed with recent generations
- **Control thinking with effort, not words.** "Answer directly, don't think" does not stop thinking on Fable 5.2 at
  medium+ or on Haiku 5.5; lower the effort instead. Remove old budget and "think less" lines. [F52, H55, O55]
- **Length:** on Fable 5.2 effort barely changes reply length; ask for the length and tone you want. [F52]
- **Absolutes are taken literally (Fable 5.2).** "Never delete files" is absolute; prefer "ask for approval before
  deleting files". Strict style limits are followed closely and can make prose choppy. Approve specific actions, not
  "continue". [F52]
- **Scope creep vs. early stops.** Higher effort can add unrequested tests, docs or files (Sonnet 5.5); say what is in
  scope. Low effort can stop early, check in, or skip verification (Sonnet 5.5, Haiku 5.5, Fable 5.2): add an explicit
  "finish the whole task and run a real check" instruction, or raise effort. [S55, H55, F52]
- **Long unattended runs (Opus 5.5)** can end a turn with a progress report: keep a checklist, re-prompt briefly while
  items are open, and cap automatic continuations at two or three. [O55]
- **Tools and search:** remove "minimise tool calls" wording when fresh facts matter and give the current date to a
  search tool; blanket "always search" over-triggers (Haiku 5.5). Fable 5.2 may start more subagents than needed at
  xhigh/max. [S55, H55, F52]
- **Emphasis:** "CRITICAL: You MUST use this tool" causes over-triggering on current models; write
  "Use this tool when ...". Drop anti-laziness lines; they cause over-work. [PBP]
- **Mid-turn user messages** placed after a tool result can be read as injection; send them as user text. [S55, H55]

## Claude Code
See `agent-files.md` for CLAUDE.md, rules, skills, hooks, task prompts and non-interactive runs. The same text
behaves differently by surface: an interactive session uses the full Claude Code system prompt and CLAUDE.md;
print mode (non-interactive) uses the full prompt but starts in Manual permission mode; an Agent SDK call uses a minimal system prompt
unless the `claude_code` preset is requested. When porting, name the surface as well as the model.
Sources: https://code.claude.com/docs/en/headless · https://code.claude.com/docs/en/agent-sdk/migration-guide

## Not verified
- Guides for Opus 5, Sonnet 5, Fable 5.1, Fable 5, Mythos 5.x and Opus 4.8 were not read in full; only the summary
  table in [PBP]. Verbosity and formatting defaults for Opus 5.5, Sonnet 5.5 and Haiku 5.5 were not found in their
  guides.
- No explicit official statement was found on the status of forced chain-of-thought scratchpads for current models.
