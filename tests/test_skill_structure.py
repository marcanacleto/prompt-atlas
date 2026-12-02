import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "prompt-atlas"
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
            if p.name in {"principles.md", "audit-and-eval.md"}:
                continue
            self.assertRegex(p.read_text(encoding="utf-8"), r"Last verified: \d{4}-\d{2}-\d{2}", p.name)

    def test_plugin_manifests_agree_with_skill(self):
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        version = re.search(r"^\s+version:\s*(\S+)", self.text, re.MULTILINE).group(1)
        self.assertEqual(plugin["name"], "prompt-atlas")
        self.assertEqual(plugin["version"], version)
        entry = next(p for p in market["plugins"] if p["name"] == plugin["name"])
        self.assertEqual(entry["source"], "./")
        self.assertEqual(entry["version"], version)

    def test_no_secrets_or_private_paths_in_published_files(self):
        patterns = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"C:\\Users\\", r"/home/[a-z]+/",
                    r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9.-]+\.[a-z]{2,}"]
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix in {".png", ".jpg", ".pyc"}:
                continue
            if path.name == "test_skill_structure.py":
                continue
            body = path.read_text(encoding="utf-8", errors="ignore")
            for pat in patterns:
                self.assertIsNone(re.search(pat, body), f"{pat} matched in {path.relative_to(ROOT)}")


if __name__ == "__main__":
    unittest.main()
