# prompt-atlas

A Claude Code skill that writes, improves, audits and ports **prompts and instruction files** for the model that will
actually run them: Claude, GPT, Gemini, open-weight models, and image/video/audio generators.

It keeps dated, sourced notes per model family, loads only the one a task needs, and reports "not measured" instead of
claiming a rewrite is better before it has been compared.

## Install

```
/plugin install prompt-atlas --marketplace marcanacleto/prompt-atlas
```

## What it does

| Mode | Use it for |
|---|---|
| **Build** | Turn a rough idea into a structured prompt; asks only the few questions that matter. |
| **Improve** | Diagnose with severity tags, rewrite, and confirm every original requirement survived. |
| **Port** | Move a prompt between models: changes mechanics, not intent, and flags features with no equivalent. |
| **Audit file** | Review CLAUDE.md, AGENTS.md, Copilot/Windsurf/Cursor rules and GEMINI.md for size, signal and the wrong layer. |
| **Debug / Eval** | Diagnose from a bad output; a small method to compare old vs. new. |

Ask in plain language, for example "Improve this system prompt for Claude" or "Port this prompt from Claude to Gemini".

## Contents

Markdown only: `skills/prompt-atlas/SKILL.md` plus reference files with a "Last verified" date and source URLs.
No scripts, hooks or servers.

Project page, documentation in Portuguese and the optional command-line linter: https://github.com/marcanacleto/prompt-atlas

## License

MIT
