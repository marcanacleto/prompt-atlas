# Evals

`cases.json` holds starter cases with binary assertions. **No results are published here because none have been
measured yet.** Add yours via pull request with the model, version, settings and date.

## Manual run
1. Pick a model and fix its settings.
2. For each case, run the input once without the skill and once with it (3 runs each if output varies).
3. Score each assertion pass/fail, preferably with a programmatic check; if you use a model judge, blind it to the
   version and spot-check by hand.
4. Record pass rate and tokens for both arms.

## With skill-creator
The `skill-creator` skill can run with/without comparisons and aggregate a benchmark; point it at
`skills/prompt-atlas` and use these cases as the eval prompts.

`flawed_prompt.txt` is a deliberately redundant and contradictory prompt used by the `audit-flawed-prompt` case
and by the linter tests' sample.
