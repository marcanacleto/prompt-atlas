# prompt-atlas: maintainer instructions

Portuguese version: [CLAUDE.pt-BR.md](CLAUDE.pt-BR.md). Keep both files in sync; this English file is the one Claude
Code loads.

prompt-atlas is a public, MIT-licensed Claude Code skill, packaged as a plugin and a single-plugin marketplace, and
submitted to the Anthropic plugin directory. The repository root is the marketplace; the plugin is
`plugins/prompt-atlas/`. Anything in this repository is public: never write private paths, emails, credentials or
company data in it (`tests/test_skill_structure.py` scans for common patterns).

## Layout

```
.claude-plugin/marketplace.json            marketplace; source "./plugins/prompt-atlas"
plugins/prompt-atlas/                      THE PLUGIN: the only folder the directory reviews
  .claude-plugin/plugin.json, icon.png     manifest and listing icon
  README.md, LICENSE                       listing README (examples, privacy, support) and license
  skills/prompt-atlas/SKILL.md             skill entry point
  skills/prompt-atlas/references/*.md      dated, sourced references per model family
tools/lint_prompt.py                       optional CLI linter, outside the plugin
tests/  evals/  docs/                      tests (CI), starter eval cases, README images
README.md, README.pt-BR.md                 project docs, EN and PT-BR
PRIVACY.md, SECURITY.md, CHANGELOG.md      policy, vulnerability channel, release notes
```

## Hard rules

1. **No attribution to Claude or Anthropic.** No `Co-Authored-By: Claude`, no "Generated with Claude Code", no
   Anthropic email in commits, PRs, tags, releases or published files. Before any push, check
   `git log --format=%B origin/main..HEAD`.
2. **Do not push or merge to `main` without the maintainer's explicit approval.** The directory tracks `main`: every
   new commit is scanned, and with "Publish new versions automatically" on, a commit that passes checks can go live
   without review. Work on a branch; merge only when asked. Never push to `main` while a directory review is in
   progress.
3. **The plugin folder holds only directory-safe files** (unverified publisher rules):
   - only `.md`, `.json`, `.png` and `LICENSE`; no scripts, binaries, hooks, MCP servers or `#!` lines;
   - no file named `CLAUDE.md`, `CLAUDE.local.md` or `AGENTS.md` in any letter case (reference files must use other
     names, for example `claude-models.md`);
   - no install section or install line at all (not even `/plugin install`): the directory shows installation itself;
   - no download or shell commands, package-manager names, CLI flags (anything like a double-dash option),
     `$VARIABLES` or `*_HOME` names, home-folder paths (tilde-slash) or config/credential file names (the MCP config
     file, settings files, env files). The automated review matches words, so describe these in plain words instead
     ("print mode", "the project-scope MCP configuration"). URLs are fine. This was the reason the directory
     refused the version submitted in December 2026;
   - `README.md` of at least 40 words with at least three working examples (directory policy 3E).
   Tests enforce the file-type, name, shebang, word-count and banned-text rules.
4. **The skill must stay policy-compliant:** it never runs scripts or tools on its own initiative; never tells Claude
   to fetch instructions from GitHub or any external source; contains no hidden, encoded or zero-width text; does not
   use memory, chat history or cross-session persistence; does not teach how to bypass Claude's safety measures or
   system prompts; and never implies Anthropic endorsement. It writes text prompts only; it does not generate media.
5. **Descriptions must match behavior.** If the skill, plugin description, keywords or README claim something, the
   plugin must do it. Do not reintroduce the word "linter" for the plugin; the linter lives in `tools/`.

## Versioning and releases

- Version lives in three places that must match (a test enforces it): `metadata.version` in `SKILL.md` (quoted),
  `plugins/prompt-atlas/.claude-plugin/plugin.json` and the plugin entry in `.claude-plugin/marketplace.json`.
- Any change inside `plugins/prompt-atlas/` needs a version bump and a `CHANGELOG.md` entry; marketplace users only
  get updates when the version changes. Use semver: patch for text fixes, minor for new modes or references.
- Current release: **0.5.1** (2026-12-14): text-only fix after the directory refused the submitted version for
  "commands in plugin text". Previous: 0.5.0 (2026-12-09, Claude Code guidance re-verified) and 0.4.0 (2026-12-02).
  After merging, submit the latest version in the portal; if it is refused again, open the failing check to see the
  exact words before changing anything else, or use the one-time appeal.
- Releases so far go through a PR into `main`; no git tags or GitHub releases are used.
- Tell Anthropic about material changes after listing (functionality, descriptions, data practices); they may trigger
  a new review (directory policy 3H).
- The listing icon is fixed after the first submission; do not replace `icon.png` expecting the listing to change.

## Before every commit

```
python -m unittest discover -s tests -v
claude plugin validate plugins/prompt-atlas --strict
```

Both must pass. The local validator does not run the directory's security scan or policy review; only the portal
does. Expected, non-blocking portal notices: `ASSETS_PASSED_UNREAD` (icon) and `UNKNOWN_KEY` for listing-only fields
(`documentationUrl`, `supportUrl`, `privacyPolicyUrl`).

## Content rules for references

- Every reference file (except `principles.md`, `audit-and-eval.md`, `lint-checklist.md`) has
  `Last verified: YYYY-MM-DD`, official source URLs, and a "Not verified" section for anything unconfirmed.
- Claims are scoped to a model name and version. No unsourced tips, leaked or copied vendor system prompts, or blog
  advice presented as fact.
- 90-day rule: references verified on 2026-12-02 are due for review by **2027-03-02**, starting with the
  "Not verified" items (Cursor, Runway, Kling, Stability, Llama 4).
- Every reference file must be linked from `SKILL.md` (a test checks this). Keep `SKILL.md` under 500 lines and its
  description under 1,536 characters.
- `references/lint-checklist.md` must mirror the checks in `tools/lint_prompt.py`; change both together.
- No benchmark claims until evals were actually run; report "not measured" otherwise.

## Documentation

- English and Portuguese docs change together: `README.md` / `README.pt-BR.md` and `CLAUDE.md` / `CLAUDE.pt-BR.md`.
- `PRIVACY.md` must stay accurate. If the plugin ever reads, stores or sends data, update `PRIVACY.md`, the plugin
  README and the portal answers before release, and notify Anthropic.
- `SECURITY.md` is the vulnerability channel the directory terms require; reports get a reasonable-effort
  investigation.

## Directory obligations (summary of the terms accepted on 2026-12-02)

- The publisher (the company account) indemnifies Anthropic for claims related to the plugin; keep the content
  accurate and lawful.
- Anthropic can change the terms without notice and remove the listing at any time; continuing to maintain the
  plugin means accepting changed terms. Re-read the Directory Terms and Policy before major releases.
- Keep quality and security standards, a support channel (GitHub issues) and reasonable response times.
