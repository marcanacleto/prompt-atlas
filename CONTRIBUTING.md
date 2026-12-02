# Contributing

## Most useful: fix or extend a model reference
Each file in `plugins/prompt-atlas/skills/prompt-atlas/references/` has a `Last verified` date and source URLs.

A good change includes:
1. The claim, scoped to a **model name and version**.
2. A link to the **official** source (vendor docs or model card) and the date you read it.
3. Updating the file's `Last verified` line, and moving anything you could not confirm to "Not verified".

Do not add unsourced "tips", leaked prompts, or advice from third-party blogs presented as fact (label such items as heuristics).

## Code and content rules
- `tools/lint_prompt.py` stays **standard library only**: no network, no subprocess, no environment access.
- Keep `SKILL.md` under 500 lines and its description under 1,536 characters (a test enforces this).
- New reference files must be linked from `SKILL.md` and declare `Last verified: YYYY-MM-DD`.
- Do not commit credentials, private paths, personal emails or customer data (a test scans for common patterns).

## Run the checks
```bash
python -m unittest discover -s tests -v
```

## Pull requests
Small and focused. Describe what you verified and how. Eval results are welcome in `evals/`: include the model,
version, settings, date and the raw pass/fail per assertion.
