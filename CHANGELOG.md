# Changelog

## 0.3.0 (2026-12-02)
- Plugin moved to `plugins/prompt-atlas/` so the submitted folder holds only Markdown, JSON and an icon, as the
  Claude plugin directory requires for unverified publishers.
- The skill no longer runs a script: the linter's checks are now `references/lint-checklist.md`. The command-line
  linter moved to `tools/lint_prompt.py` (optional, outside the plugin).
- `references/claude.md` renamed to `references/claude-models.md` (the directory reserves the `claude.md` name).
- SKILL.md front matter values quoted.

## 0.2.0 (2026-12-02)
- Packaged as a Claude Code plugin: `.claude-plugin/plugin.json`, a single-plugin `marketplace.json` and a listing icon.
- README (EN and PT-BR): install with `/plugin install` as the recommended path; manual copy still supported.
- Skill content unchanged.

## 0.1.0 (2026-12-02)
- Initial release: skill entry point with six modes, seven reference files, offline linter, starter eval cases,
  EN and PT-BR documentation.
- References verified against official vendor documentation on 2026-12-02; unverified items are labelled.
- No benchmark results yet.
