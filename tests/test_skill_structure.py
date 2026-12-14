import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_DIR = ROOT / "plugins" / "prompt-atlas"
SKILL_DIR = PLUGIN_DIR / "skills" / "prompt-atlas"
SKILL = SKILL_DIR / "SKILL.md"


def frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert m, "SKILL.md must start with YAML frontmatter"
    fields: dict[str, str] = {}
    key = None
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if top and not line.startswith(" "):
            key = top.group(1)
            fields[key] = top.group(2).strip().lstrip(">-").strip()
        elif key and line.startswith(" "):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


class SkillStructureTests(unittest.TestCase):
    def setUp(self):
        self.text = SKILL.read_text(encoding="utf-8")
        self.fm = frontmatter(self.text)

    def test_required_fields(self):
        self.assertEqual(self.fm["name"], "prompt-atlas")
        self.assertTrue(self.fm["description"])

    def test_description_fits_listing_budget(self):
        self.assertLessEqual(len(self.fm["description"]), 1536)

    def test_skill_md_is_lean(self):
        self.assertLess(len(self.text.splitlines()), 500)

    def test_every_reference_is_linked_and_exists(self):
        linked = set(re.findall(r"references/([A-Za-z0-9_.-]+\.md)", self.text))
        on_disk = {p.name for p in (SKILL_DIR / "references").glob("*.md")}
        self.assertEqual(linked, on_disk)

    def test_references_declare_verification_date(self):
        for p in (SKILL_DIR / "references").glob("*.md"):
            if p.name in {"principles.md", "audit-and-eval.md", "lint-checklist.md"}:
                continue
            self.assertRegex(p.read_text(encoding="utf-8"), r"Last verified: \d{4}-\d{2}-\d{2}", p.name)

    def test_plugin_manifests_agree_with_skill(self):
        plugin = json.loads((PLUGIN_DIR / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        version = re.search(r"^\s+version:\s*\"?([^\"\s]+)\"?", self.text, re.MULTILINE).group(1)
        self.assertEqual(plugin["name"], "prompt-atlas")
        self.assertEqual(plugin["version"], version)
        entry = next(p for p in market["plugins"] if p["name"] == plugin["name"])
        self.assertEqual(entry["source"], "./plugins/prompt-atlas")
        self.assertEqual(entry["version"], version)

    def test_plugin_folder_holds_only_directory_safe_files(self):
        # The plugin directory refuses scripts and agent-instruction filenames from unverified publishers.
        allowed_suffixes = {".md", ".json", ".png"}
        reserved = {"claude.md", "claude.local.md", "agents.md"}
        for path in PLUGIN_DIR.rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            rel = path.relative_to(PLUGIN_DIR)
            self.assertTrue(path.suffix in allowed_suffixes or path.name == "LICENSE", f"not allowed: {rel}")
            self.assertNotIn(path.name.lower(), reserved, f"reserved name: {rel}")
            if path.suffix != ".png":
                self.assertFalse(path.read_text(encoding="utf-8").startswith("#!"), f"shebang: {rel}")
        readme_words = len((PLUGIN_DIR / "README.md").read_text(encoding="utf-8").split())
        self.assertGreaterEqual(readme_words, 40)

    def test_plugin_text_has_no_commands_or_config_names(self):
        # The directory's automated review matches words: install steps, download/shell commands, package-manager
        # names, $VARIABLES, CLI flags, home-folder paths and config/credential file names are refused in any
        # plugin file, the README and plugin.json included. Links (URLs) are allowed.
        banned = [
            r"(?im)^#+\s*install", r"/plugin install", r"\b(?:npm|npx|pnpm|yarn|pipx?|brew|apt(?:-get)?|winget)\b",
            r"\b(?:curl|wget|sudo|chmod)\b", r"git clone", r"\$\{?[A-Z_][A-Z0-9_]+", r"\bclaude -p\b",
            r"`-{1,2}[a-z]", r"~/", r"\b[A-Z][A-Z0-9]*_HOME\b",
            r"\.mcp\.json|settings(?:\.local)?\.json|\.env\b|credentials?\.json|\.npmrc|\.netrc",
        ]
        for path in PLUGIN_DIR.rglob("*"):
            if not path.is_file() or path.suffix not in {".md", ".json"}:
                continue
            body = re.sub(r"https?://\S+", "", path.read_text(encoding="utf-8"))
            for pat in banned:
                self.assertIsNone(re.search(pat, body), f"{pat} in {path.relative_to(PLUGIN_DIR)}")

    def test_no_secrets_or_private_paths_in_published_files(self):
        patterns = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"C:\\Users\\", r"/home/[a-z]+/",
                    r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9.-]+\.[a-z]{2,}"]
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix in {".png", ".jpg", ".pyc"}:
                continue
            if path.name in {"test_skill_structure.py", "CLAUDE.local.md"}:  # local file is git-ignored
                continue
            body = path.read_text(encoding="utf-8", errors="ignore")
            for pat in patterns:
                self.assertIsNone(re.search(pat, body), f"{pat} matched in {path.relative_to(ROOT)}")


if __name__ == "__main__":
    unittest.main()
