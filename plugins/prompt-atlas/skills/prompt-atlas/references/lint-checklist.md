# Lint checklist

Cheap, mechanical checks to run by reading the prompt before the full audit. They find candidates for review,
not verdicts: the context may justify any of them. Report each hit with its line and a one-line fix.
Works for English and Portuguese prompts.

| Code | Look for | Severity | Suggested fix |
|---|---|---|---|
| `vague-term` | Subjective words with no measurable target: etc, and so on, good, nice, better, best, appropriate, as needed, some, various, stuff, things, quickly, robust, high quality, professional, optimize, improve. PT: bom/boa, melhor, adequado, conforme necessário, algumas, diversos, coisas, rápido, robusto, profissional, otimizar, melhorar | info | Say what result you want and how it is checked |
| `shouted-emphasis` | Three or more ALL-CAPS emphasis words (NEVER, ALWAYS, MUST, CRITICAL, IMPORTANT, ABSOLUTELY, NUNCA, SEMPRE, OBRIGATÓRIO, CRÍTICO, IMPORTANTE) | warn | One calm sentence with the reason; recent models over-apply shouted rules |
| `forced-cot` | "think step by step", "let's think", "chain of thought", "reason through", "pense passo a passo", "explique seu raciocínio" | info | Model-dependent: can help non-reasoning models, wastes tokens or hurts on reasoning models. Check the target's reference |
| `no-output-format` | A prompt longer than a sentence or two that never states structure, length, schema or an example (no mention of JSON, YAML, XML, Markdown, table, list, sections, template, CSV, code block) | warn | Add the output contract |
| `mostly-negative` | Four or more negations (do not, never, avoid, não, nunca, evite) making up more than ~40% of the sentences | info | State what to do, then list the few real exclusions |
| `duplicate` / `near-duplicate` | The same instruction (6+ words) repeated verbatim or almost verbatim | warn / info | Keep one copy in the most relevant place |
| `possible-conflict` | Both sides of a pair present: brevity vs. depth (concise/brief vs. detailed/thorough); formal vs. casual; "never ask" vs. "ask for clarification"; "only output JSON/code" vs. "explain/justify". Note the line of each side; words alone do not prove a clash | warn | Read both lines in context; if they clash, pick one or state which wins and when |
| `long` | More than ~4,000 tokens (estimate characters / 4 for English, / 3.5 for Portuguese or code) | info | Move rarely-used material to files loaded on demand |

Token counts from characters are estimates. When cost matters, count with the vendor's tokenizer.

A standalone command-line version of these checks lives in the project repository (`tools/` folder) for people who
want to run them in CI; the skill does not need it.
