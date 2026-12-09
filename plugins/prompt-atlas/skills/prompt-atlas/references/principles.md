# Cross-model principles

Durable advice that held across vendors' official guides as of 2026-12. Model-specific
exceptions live in the per-family files. When a family file contradicts this one, the family file wins.

## The prompt skeleton

1. **Goal and audience.** What the output is for and who reads it. Context beats a generic persona.
2. **Inputs.** Wrap each kind of content in its own delimiter (XML tags or Markdown headers). Name them.
3. **Constraints, each with a reason.** "Plain text only, it is read aloud by TTS" generalises;
   "NEVER use markdown" does not.
4. **Output contract.** Structure, length, language, schema, or a filled example. Prefer a schema or
   the vendor's structured-output feature over prose when the output is parsed by code.
5. **Missing-information policy.** Say what to do when data is absent or contradictory
   (ask, assume and state the assumption, or return `null`). This is the cheapest hallucination control.
6. **Done criteria / self-check.** A short list the model verifies before answering.

## Rules of thumb

- **Say what to do, not only what to avoid.** Keep a few real exclusions; turn the rest into positives.
- **Examples:** 3 to 5, diverse, include one edge case. Wrap them so they are not mistaken for instructions.
  Reasoning models often do better zero-shot first; add examples only to fix an observed failure.
- **Calm emphasis.** Recent flagship models over-apply ALL-CAPS and "always/never". One sentence with the
  reason is stronger than three shouted ones.
- **Goals for reasoning models, steps for non-reasoning models.** Do not script "think step by step" for
  models that already reason; do consider it for small or non-reasoning ones.
- **Long inputs:** put the documents first and the question last (documented for Claude and Gemini);
  repeat the key instruction after very long context if results drift.
- **One source of truth.** Never state the same rule twice; duplicates drift and later conflict.
  Give a precedence rule where two instructions can collide.
- **Stable first, variable last.** Put reusable instructions at the top and per-request input at the end;
  it helps prompt caching on most APIs.
- **Right altitude.** Specific enough to steer, general enough not to be a brittle if/else tree.
  Start minimal, run it, then add only what fixes observed failures.
- **Verify, do not trust.** Give the model a way to check its own work that returns pass or fail (tests, schema
  validation, a build exit code, a rubric) and ask for the evidence. For coding agents this line usually beats
  any amount of extra instruction (documented for Claude Code; see `agent-files.md`).
- **Do not script what the agent already does.** Current agentic models (documented for Claude) pick their own tools
  and steps; describe the goal,
  the constraints and the check, and leave out step-by-step tool recipes unless a failure was observed.

## Token discipline

- A shorter prompt wins only if it keeps every requirement. Cut: repeated rules, generic praise,
  restated task titles, examples that teach the same thing twice.
- Move rarely-used material out of always-loaded files into on-demand files or skills.
- Standing instruction files (CLAUDE.md, AGENTS.md) are paid for on every request: keep facts the
  model cannot derive from the repo, drop what it can read itself.
- Count with the vendor's tokenizer when cost matters; character-based counts are only a rough estimate.

## Measuring a rewrite

A rewrite is an unverified hypothesis until compared. Use 5 to 10 real inputs, the same model and settings,
a fixed rubric, and compare old vs new on quality and tokens. See `audit-and-eval.md`.
