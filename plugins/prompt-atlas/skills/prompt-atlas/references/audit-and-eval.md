# Audit rubric, porting and evaluation

## Audit: what to look for
Classify each finding as **Blocker** (will cause wrong output), **Risk** (may cause wrong output) or **Polish**.

| Check | Typical finding |
|---|---|
| Goal and audience | Task stated, purpose or reader missing |
| Contradictions | "be brief" and "be exhaustive"; two rules with no precedence |
| Redundancy | Same rule said twice, drifting wording |
| Ambiguity | Subjective words ("good", "robust"), undefined terms, unclear referents |
| Missing inputs policy | No instruction for absent, malformed or conflicting data |
| Output contract | No format, length, language or schema; no example |
| Emphasis | Stacked ALL-CAPS, "never/always" without reasons |
| Model fit | Technique outdated for the target model (see its reference file) |
| Safety of inputs | Untrusted text mixed with instructions without delimiters |
| Verification | No self-check, no test command, no done criteria |
| Placement (instruction files) | Rule in the wrong layer: always-loaded text that belongs in a path-scoped rule or skill, a zero-exception rule written as text instead of a hook or deny rule, personal paths in a shared file, content the agent can read from the repo |
| Unattended runs | Headless or CI prompt with no output contract, no stop condition, or untrusted issue text pasted as instructions |
| Cost | Boilerplate, duplicated context, rarely-used content that is always loaded |

Apply `lint-checklist.md` first for cheap candidates, then read the whole prompt: mechanical checks cannot see intent.

## Preserve intent
Before returning a rewrite, list the original requirements (numbered) and confirm each one still appears.
If a requirement was removed on purpose, say so and why. Never "improve" by adding requirements the user did not state;
list suggested additions separately as questions.

## Porting a prompt between models
1. Read the source and target reference files.
2. Keep the requirements; change only mechanics: surface (chat, API, interactive agent, headless run),
   roles/message layout, delimiters, reasoning controls, structured-output mechanism, emphasis style, sampling
   parameters, caching order.
3. Flag anything with no equivalent on the target (for example prefill, `temperature` on newer models,
   system prompts on some reasoning models) and say what replaces it.
4. Deliver the port plus a checklist of behaviours to test on the target.

## Evaluating a rewrite (do not skip for anything important)
1. Collect 5 to 10 realistic inputs, including 2 edge cases (missing data, contradictory data, hostile text).
2. Fix the model, version, settings and context. Change one thing at a time.
3. Write 3 to 6 binary assertions per case ("returns valid JSON", "states the assumption", "no fabricated source").
   Prefer programmatic checks (schema validation, regex, tests) over a model judge.
4. Run old and new prompts, 3 runs each when output varies. Record pass rate and tokens.
5. If using a model as judge: blind it to which version produced the output, randomise order, spot-check by hand,
   and never let the judge be the same prompt under test.
6. Report: pass rate old vs new, tokens old vs new, regressions, and what remains unmeasured.
   If no runs were done, say "not measured" instead of implying improvement.

For building and benchmarking skills themselves, use the skill-creator skill; this file covers prompts.

## Report template
```
Diagnosis (3 to 6 bullets, severity-tagged)
Rewritten prompt (code block, ready to paste)
Changes and why (map each to a diagnosis bullet)
Requirements preserved (numbered, all present)
Test plan (inputs, assertions) / Results (or "not measured")
Assumptions and facts to verify (model version, dates)
```
