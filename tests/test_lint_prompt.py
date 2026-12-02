import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "lint_prompt.py"
sys.path.insert(0, str(SCRIPT.parent))

import lint_prompt  # noqa: E402


def codes(text: str) -> set[str]:
    return {f["code"] for f in lint_prompt.lint(text)["findings"]}


class LintTests(unittest.TestCase):
    def test_flawed_prompt_is_flagged(self):
        text = (
            "You must ALWAYS write good, professional code. NEVER be wrong. IMPORTANT: think step by step.\n"
            "Be concise. Be detailed and exhaustive in every answer.\n"
            "Always write good professional code in every single answer you give.\n"
            "Always write good professional code in every single answer you give.\n"
        )
        found = codes(text)
        for expected in ("vague-term", "shouted-emphasis", "forced-cot", "duplicate",
                         "possible-conflict", "no-output-format"):
            self.assertIn(expected, found)

    def test_clean_prompt_has_few_findings(self):
        text = (
            "Summarize the attached incident report for an engineering manager.\n"
            "Return JSON with keys: summary (max 60 words), root_cause, next_steps (list of 3).\n"
            "If the report lacks a root cause, set root_cause to null instead of guessing.\n"
        )
        found = codes(text)
        self.assertNotIn("shouted-emphasis", found)
        self.assertNotIn("no-output-format", found)
        self.assertNotIn("duplicate", found)

    def test_portuguese_patterns(self):
        text = "Pense passo a passo. Seja conciso. Seja detalhado e completo. Faça o melhor possível, etc."
        found = codes(text)
        self.assertIn("forced-cot", found)
        self.assertIn("possible-conflict", found)
        self.assertIn("vague-term", found)

    def test_token_estimate_uses_ratio(self):
        report = lint_prompt.lint("a" * 400, chars_per_token=4.0)
        self.assertEqual(report["estimated_tokens"], 100)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = Path(tmp) / "p.txt"
            good.write_text("Return a JSON list of three names.\n", encoding="utf-8")
            ok = subprocess.run([sys.executable, "-I", str(SCRIPT), str(good), "--json"],
                                capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0)
            json.loads(ok.stdout)

            missing = subprocess.run([sys.executable, "-I", str(SCRIPT), str(Path(tmp) / "nope.txt")],
                                     capture_output=True, text=True)
            self.assertEqual(missing.returncode, 2)

            empty = Path(tmp) / "e.txt"
            empty.write_text("  \n", encoding="utf-8")
            res = subprocess.run([sys.executable, "-I", str(SCRIPT), str(empty)],
                                 capture_output=True, text=True)
            self.assertEqual(res.returncode, 2)

    def test_conflict_reports_both_lines(self):
        text = "Return a JSON object.\nBe concise.\nUse plain words.\nGive a detailed answer.\n"
        hits = [f for f in lint_prompt.lint(text)["findings"] if f["code"] == "possible-conflict"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["line"], 2)
        self.assertIn("lines 2 and 4", hits[0]["message"])

    def test_non_finite_ratio_is_rejected(self):
        for bad in (float("nan"), float("inf"), 0.0, -1.0):
            with self.assertRaises(ValueError):
                lint_prompt.estimate_tokens("abc", bad)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "p.txt"
            p.write_text("Return a JSON list of three names.\n", encoding="utf-8")
            for bad in ("nan", "inf"):
                res = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--chars-per-token", bad],
                                     capture_output=True, text=True)
                self.assertEqual(res.returncode, 2, bad)

    def test_strict_returns_one_on_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.txt"
            bad.write_text("Read the customer message carefully and then respond to the customer politely "
                           "while considering everything that the customer wrote in the message above, "
                           "and make sure the customer feels heard by the support team at all times.\n",
                           encoding="utf-8")
            res = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad), "--strict"],
                                 capture_output=True, text=True)
            self.assertEqual(res.returncode, 1)


if __name__ == "__main__":
    unittest.main()
