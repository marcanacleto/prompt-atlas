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

## Examples

Ask in plain language:

1. "Improve this system prompt for Claude: *(paste the prompt)*"
2. "Port this prompt from Claude to Gemini and tell me what has no equivalent."
3. "Audit my CLAUDE.md. What should move to a skill or a hook?"
4. "Write an image-generation prompt for a product photo on a white background, suited to the target model."
5. "Why does this prompt keep returning prose instead of JSON? Here is a bad output: *(paste)*"

The plugin writes text prompts only; it does not generate images, video or audio.

## Contents

Markdown only: `skills/prompt-atlas/SKILL.md` plus reference files with a "Last verified" date and source URLs.
No scripts, hooks or servers.

## Privacy

The plugin collects, stores and sends no data. It has no network access and no connectors; it works only with the
text you give Claude in the conversation. Full policy: https://github.com/marcanacleto/prompt-atlas/blob/main/PRIVACY.md

## Support

- Questions and bugs: https://github.com/marcanacleto/prompt-atlas/issues
- Security reports: see https://github.com/marcanacleto/prompt-atlas/blob/main/SECURITY.md

Project page, documentation in Portuguese and the optional command-line linter: https://github.com/marcanacleto/prompt-atlas

## License

MIT
