# Instruction files for coding agents

Last verified: 2026-12-02. Standing files are paid for on every request: write facts the agent cannot derive
from the repo, keep them short, and move procedures to on-demand skills.

## Claude Code
Sources: https://code.claude.com/docs/en/memory · https://code.claude.com/docs/en/best-practices ·
https://code.claude.com/docs/en/skills

- CLAUDE.md is context, not enforcement. Specific, concise instructions are followed more reliably.
- Target under about 200 lines. `@imports` organise a file but do not reduce its context cost.
  Move area-specific guidance to `.claude/rules/` with `paths:` frontmatter so it loads only when relevant.
- Keep: build/test commands, conventions the code does not reveal, hard "always do X" rules.
  Drop: architecture and file layout the agent can read. Personal preferences go in a git-ignored `CLAUDE.local.md`.
- The most valuable single line is usually the command that verifies the work (tests, typecheck).
- Multi-step procedures and long reference material belong in **skills** (loaded on demand).
- Rules with zero exceptions belong in **hooks** or deny rules, which are deterministic; if emphasis in CLAUDE.md keeps
  failing, move the rule to a hook.
- Skill descriptions are always in context: lead with the key use case and when to use it. Description plus
  `when_to_use` is truncated at 1,536 characters in the listing. Keep SKILL.md under 500 lines; put detail in
  linked files and say when to read each. Use `disable-model-invocation: true` for side-effect workflows.
- Do not use emphasis words to force compliance on current models; the docs say it makes Claude over-apply the rule.

## AGENTS.md (open standard)
Source: https://agents.md
- Plain Markdown, no required fields, at the repo root with optional nested files; the closest file to the edited file
  wins and explicit chat prompts override it. Many tools read it. No size limit is stated by the standard.

## OpenAI Codex
Source: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Global file in `~/.codex` (or `CODEX_HOME`), then project files from the Git root down to the working directory.
  One file per directory, checked in order `AGENTS.override.md`, `AGENTS.md`, then configured fallbacks.
  Files are concatenated root-down (deeper overrides) and capped by `project_doc_max_bytes` (default 32 KiB).

## GitHub Copilot
Source: https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions
- `.github/copilot-instructions.md` for repo-wide rules; `.github/instructions/NAME.instructions.md` with `applyTo`
  globs for path-specific rules; `AGENTS.md` (nearest wins) and a root `CLAUDE.md` or `GEMINI.md` are also read.
  Priority: personal, then repository, then organisation.

## Windsurf
Source: https://docs.devin.ai/desktop/cascade/memories
- `.windsurf/rules/*.md` with optional `trigger` frontmatter (`always_on`, `glob`, `model_decision`, `manual`),
  global rules file, legacy `.windsurfrules`; `AGENTS.md` is read as an always-on rule. Prefer short, specific bullets.

## Cursor (not verified)
The official Cursor docs could not be reached in this verification pass. Commonly used: `.cursor/rules/*.mdc`
with `description`, `globs` and `alwaysApply` frontmatter, plus `AGENTS.md`. Confirm against Cursor's current docs.

## Gemini CLI
`GEMINI.md` is the equivalent convention; see `gemini-open-weight.md`.
