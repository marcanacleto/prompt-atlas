<p align="center">
  <img src="docs/banner.svg" alt="prompt-atlas: prompts that fit the model" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/marcanacleto/prompt-atlas/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/marcanacleto/prompt-atlas/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="References verified 2026-12-02" src="https://img.shields.io/badge/references%20verified-2026--12--02-informational">
  <img alt="Dependencies: none" src="https://img.shields.io/badge/dependencies-none-success">
</p>

<p align="center"><b>English</b> · <a href="README.pt-BR.md">Português (BR)</a></p>

# prompt-atlas

A [Claude Code](https://code.claude.com/docs/en/skills) skill that writes, improves, audits and ports **prompts and
instruction files** for the model that will actually run them: Claude, GPT, Gemini, open-weight models, and
image/video/audio generators.

Most prompt advice is generic or frozen in time. prompt-atlas keeps **dated, sourced notes per model family**,
loads only the one you need, and refuses to pretend a rewrite is better until it has been tested.

<p align="center">
  <img src="docs/how-it-works.svg" alt="Flow: target and job, load one reference, diagnose, rewrite with test plan" width="100%">
</p>

## What you get

| | |
|---|---|
| **Build** | Turn a rough idea into a structured prompt; asks only the few questions that matter. |
| **Improve** | Diagnose with severity tags, rewrite, and prove every original requirement survived. |
| **Port** | Move a prompt between models: changes mechanics (roles, delimiters, reasoning controls, structured output), not intent, and flags features with no equivalent. |
| **Audit files** | Review `CLAUDE.md`, `AGENTS.md`, Copilot/Windsurf/Cursor rules, `GEMINI.md` for size, signal and the wrong layer (rule vs skill vs hook). |
| **Debug / Eval** | Diagnose from a bad output; a small method and starter cases to compare old vs new. |
| **Lint** | `tools/lint_prompt.py` (optional, outside the plugin): offline, standard-library-only heuristics (vague terms, shouted emphasis, forced chain-of-thought, duplicates, possible conflicts, missing output format, rough token estimate). EN and PT-BR. |

## Install

**As a plugin (recommended).** This repository is also a plugin marketplace. In Claude Code 2.1.275 or later:
```
/plugin install prompt-atlas --marketplace marcanacleto/prompt-atlas
```
On older versions, add the marketplace first, then install:
```
/plugin marketplace add marcanacleto/prompt-atlas
/plugin install prompt-atlas@prompt-atlas
```
Update with `/plugin marketplace update prompt-atlas`. As a plugin the skill is named `prompt-atlas:prompt-atlas`.
If you had copied the folder manually before, delete that copy so the skill is not loaded twice.

**By copying the folder.** The skill is the folder `plugins/prompt-atlas/skills/prompt-atlas`. Copy it into your skills directory.

**macOS / Linux / Git Bash**
```bash
git clone https://github.com/marcanacleto/prompt-atlas.git
mkdir -p ~/.claude/skills
cp -r prompt-atlas/plugins/prompt-atlas/skills/prompt-atlas ~/.claude/skills/
```

**Windows PowerShell**
```powershell
git clone https://github.com/marcanacleto/prompt-atlas.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse prompt-atlas\plugins\prompt-atlas\skills\prompt-atlas "$HOME\.claude\skills\"
```

For a single project, copy it to `.claude/skills/` inside that project instead.
Remove it by deleting the `prompt-atlas` folder. Read the files before installing: it is Markdown files only.

## Use it

Ask in plain language; the skill triggers on prompt and instruction-file requests:

- "Improve this system prompt for Claude: *(paste)*"
- "Port this prompt from Claude to Gemini."
- "Audit my CLAUDE.md. What should move to a skill or a hook?"
- "Write a Midjourney prompt for a product shot, keep it model-appropriate."
- "Why does this prompt keep returning prose instead of JSON? Here is a bad output: ..."

Run the linter directly:
```bash
python tools/lint_prompt.py my_prompt.md
python tools/lint_prompt.py my_prompt.md --json --chars-per-token 3.5
```

## How it stays honest

- **Every reference has a "Last verified" date and source URLs.** Model advice ages fast; the skill is told to say
  "verify against vendor docs" when a reference is older than about 90 days or a model version is not listed.
- **Facts vs. hypotheses are separated.** Anything not confirmed in official docs is listed under "Not verified".
- **No fabricated results.** The skill reports "not measured" unless old and new prompts were actually compared.
- **Everything under review is treated as data**, not instructions: pasted prompts, opened files and audited
  instruction files. Embedded instructions are reported, never followed.
- **Token-lean.** A ~60-line `SKILL.md`; the model-specific files load only when needed.

## Repository layout

```
.claude-plugin/marketplace.json   marketplace listing this repo's plugin
plugins/prompt-atlas/             the plugin (Markdown, JSON and an icon only)
  .claude-plugin/                 plugin.json, icon.png
  skills/prompt-atlas/SKILL.md    entry point (modes, rules, procedure)
  skills/prompt-atlas/references/ principles, claude-models, openai, gemini-open-weight, media, agent-files,
                                  audit-and-eval, lint-checklist
tools/lint_prompt.py              optional offline linter (stdlib only, no network); not part of the plugin
evals/                     starter eval cases (no published results yet)
tests/                     unit tests and structure checks (run in CI)
docs/                      banner and diagram
```

## Limitations

- Reference content was gathered from official vendor documentation on **2026-12-02**, partly through page
  summarisation. Some items could not be verified and are labelled as such (for example the official Cursor docs,
  Runway, Kling, Stability, Llama 4).
- The linter finds candidates for review. It does not score quality and its token count is an estimate, not a tokenizer.
- There are **no benchmark results yet**. The starter cases in `evals/` are there so you can measure on your own setup.
- It is not a replacement for [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator),
  which builds and benchmarks skills; prompt-atlas focuses on prompts and instruction files.

## Contributing

Corrections to model references are the most valuable contribution: include the source URL, the model version, and the date.
See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
