# Instruction files for coding agents

Last verified: 2026-12-09 (Claude Code section; other sections 2026-12-02). Standing files are paid for on every
request: write facts the agent cannot derive from the repo, keep them short, and move procedures to on-demand skills.

## Claude Code
Sources: [BP] https://code.claude.com/docs/en/best-practices · [MEM] https://code.claude.com/docs/en/memory ·
[EXT] https://code.claude.com/docs/en/features-overview · [SK] https://code.claude.com/docs/en/skills ·
[ST] https://code.claude.com/docs/en/settings · [HL] https://code.claude.com/docs/en/headless ·
[CL] https://code.claude.com/docs/en/changelog · [SDK] https://code.claude.com/docs/en/agent-sdk/migration-guide ·
[GA] https://code.claude.com/docs/en/github-actions. The pages carry no date; versions below come from [CL].

**What the file is.** CLAUDE.md is context, not enforcement: it reaches Claude as a user message after the system
prompt. Specific, concise instructions are followed more reliably. [MEM]

**What to write.** Test each line: could Claude find it by reading the code, and would it look? If both, leave it
out. Keep exact test/typecheck/lint commands, misleading code, decisions not visible in the repo, and anything
corrected twice. Drop architecture, file layout and dependency lists. The most useful single line is usually the
command that verifies the work. After `/init` the work is mostly removing lines. [BP]
- Name the team's tools rather than documenting them: a CLI is usually enough (pointing Claude at the tool's own
  help output is enough); use MCP for systems without a CLI; put "how to use these tools well" in a skill. A shared
  MCP server belongs in the project-scope MCP configuration committed with the repo. [BP, EXT]
- No IMPORTANT / ALL CAPS: piling on emphasis makes Claude over-apply the rule. A rule that keeps being missed
  needs a hook or a shorter file, not louder words. [BP]

**Where it goes (scopes are added together, never overridden).** Managed policy, user (CLAUDE.md in the user's Claude
folder), project (CLAUDE.md at the repo root or in its `.claude` folder) and local (CLAUDE.local.md, git-ignored) all
load, broadest first. When two conflict, Claude may follow either: remove the conflict instead of relying on order. [MEM]

| Content | Place | Loads |
|---|---|---|
| Build/test commands, team conventions | `CLAUDE.md` (under about 200 lines) | Every session |
| Guidance for one language or folder | `.claude/rules/*.md` with `paths:` (v2.0.64), or a nested `CLAUDE.md` | When a matching file is touched |
| Personal preferences, local paths | `CLAUDE.local.md` | Every session, this checkout only |
| Procedures, long reference, tool know-how | Skill (`.claude/skills/<name>/SKILL.md`) | On demand |
| Rules with zero exceptions | Hook, `permissions.deny`, managed settings | Enforced by the harness |
| What Claude learns while working | Auto memory (v2.1.32), `MEMORY.md` index: first 200 lines / 25 KB | Every session, this machine |

Sources: [MEM, EXT, BP]. `@imports` (up to four hops) organise a file but do not reduce its context cost. Custom
slash commands were merged into skills (v2.1.3); `.claude/commands/` still works. Settings follow precedence
(managed > command line > local project > shared project > user) and permission lists merge. [MEM, SK, ST]

**Keeping it current.** Edit when Claude repeats a mistake, a review flags something it should have known, or the
same correction is typed again: "a repeated mistake or a recurring review comment is a CLAUDE.md edit". Review
nested files and rules too. `/doctor prompt-audit` (v2.1.283) reports instructions written for older models,
references to missing files and contradictions. The `#` shortcut was removed (v2.0.70): "remember this" now goes to
auto memory, which is private; ask explicitly to add a line to CLAUDE.md for the team. [BP, MEM, CL]

**AGENTS.md.** Read natively since v2.1.277, by default only when no `CLAUDE.md` or `CLAUDE.local.md` exists, so
adding a personal `CLAUDE.local.md` silently stops it from loading. For several agents, keep a `CLAUDE.md` that
contains `@AGENTS.md` plus Claude-specific lines. [MEM, CL]

**Skills.** Descriptions are always in context: lead with the key use case and when to use it. Description plus
`when_to_use` is truncated at 1,536 characters in the listing. Keep SKILL.md under 500 lines; put detail in linked
files and say when to read each. Use `disable-model-invocation: true` for side-effect workflows. [SK]

**Task prompts in a session.** Name the file, describe the symptom and say what "fixed" looks like. Give a check
that returns pass or fail (test, build exit code, screenshot against the mock) and ask for the evidence. For vague
requirements, have Claude interview you and write a spec, then build from it in a fresh session; plan mode is
optional for changes you want to review first. Effort, not words like "think hard", sets how long Claude thinks.
Do not script tool steps the agent already knows (git history, commit and PR). [BP]

**Non-interactive runs (print mode, Agent SDK).** The prompt has no one to ask. [HL, BP]
- State what done looks like, how it checks its work, what it may touch, what stops it (turn and budget limits)
  and who signs off.
- Fix the output contract in the prompt ("Reply OK or FAIL", "return nothing else") or use the JSON schema option;
  the result is in `structured_output`, which is absent when the run ends without valid output, so callers must check.
- Since v2.1.302 print mode starts in Manual mode (anything needing approval is denied). Bare mode skips CLAUDE.md,
  skills, hooks and MCP and is the recommended mode for scripts. Without it, print mode runs the project's hooks and
  MCP servers.
- The Agent SDK uses a minimal system prompt unless you request the `claude_code` preset; it still loads CLAUDE.md
  unless `settingSources` is `[]` [SDK]. Prefer appending to the system prompt over replacing it: replacing drops tool
  guidance and safety instructions.
- In CI, pass identifiers (repo, issue number) and let Claude read the issue: whoever opens an issue controls its
  text. Treat that text as data. [GA]

## AGENTS.md (open standard)
Source: https://agents.md
- Plain Markdown, no required fields, at the repo root with optional nested files; the closest file to the edited file
  wins and explicit chat prompts override it. Many tools read it. No size limit is stated by the standard.

## OpenAI Codex
Source: https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Global file in the user's Codex home folder (relocatable by configuration), then project files from the Git root down to the working directory.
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

## Not verified
- Calendar dates for Claude Code v2.1.3, v2.1.81 (bare mode), v2.1.277 (AGENTS.md, between 2026-09-18 and
  2026-09-22) and v2.1.302; the docs changelog was not read for each of them.
- The release that added the JSON schema option, `/goal` and `/verify`.
- Whether the AGENTS.md default and the 200-line target apply unchanged to every surface (web, cloud sessions).
