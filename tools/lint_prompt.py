#!/usr/bin/env python3
"""lint_prompt.py - fast, offline, heuristic checks for prompts and instruction files.

Standard library only. No network, no subprocess, no environment access.
Heuristics find *candidates* for review; they are not a quality score.
Confirm every finding by reading the prompt and, ideally, by running an eval.

Usage:
    python lint_prompt.py PROMPT.md [--json] [--chars-per-token 4.0] [--strict]
    cat prompt.txt | python lint_prompt.py -

Exit codes: 0 ok, 1 findings present and --strict set, 2 bad input.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

MAX_BYTES = 2_000_000

VAGUE = {
    "en": ["etc", "and so on", "good", "nice", "better", "best", "appropriate",
           "as needed", "some", "various", "stuff", "things", "quickly", "robust",
           "high quality", "high-quality", "professional", "optimize", "improve"],
    "pt": ["etc", "bom", "boa", "melhor", "adequado", "conforme necessário",
           "algumas", "diversos", "coisas", "rápido", "robusto", "profissional",
           "otimizar", "melhorar"],
}

# Emphasis words that are often shouted; newer models tend to over-apply them.
SHOUT = re.compile(r"\b(?:NEVER|ALWAYS|MUST|CRITICAL|IMPORTANT|ABSOLUTELY|NUNCA|SEMPRE|OBRIGATÓRIO|CRÍTICO|IMPORTANTE)\b")

COT = re.compile(
    r"think step[- ]by[- ]step|let'?s think|chain[- ]of[- ]thought|reason (?:step|through)|"
    r"pense passo a passo|raciocine passo a passo|explique seu racioc[ií]nio",
    re.IGNORECASE,
)

FORMAT_HINT = re.compile(
    r"\b(json|yaml|xml|markdown|table|tabela|bullet|list|lista|schema|format|formato|"
    r"csv|code block|bloco de código|sections?|seções|headings?|template)\b",
    re.IGNORECASE,
)

NEGATION = re.compile(r"\b(?:do not|don't|never|avoid|não|nunca|evite)\b", re.IGNORECASE)

CONFLICT_PAIRS = [
    (r"\b(concise|brief|short|terse|conciso|breve|curto)\b",
     r"\b(detailed|thorough|exhaustive|comprehensive|in[- ]depth|detalhad[oa]|completo|exaustivo|aprofundad[oa])\b",
     "brevity vs. depth"),
    (r"\b(formal)\b", r"\b(casual|informal|conversational|descontra[ií]d[oa])\b", "formal vs. casual tone"),
    (r"\b(do not|don't|never|não|nunca) ask\b|\b(não|nunca) pergunt", r"\bask (?:the user |me )?(?:for |any |clarif)|\bpergunte\b",
     "never ask vs. ask for clarification"),
    (r"\b(only|just|somente|apenas) (?:output |return |responda com |retorne )?(?:json|code|código)\b",
     r"\bexplain|\bexplique|\bjustif", "output-only format vs. explanation"),
]


@dataclass
class Finding:
    severity: str  # "info" | "warn"
    code: str
    message: str
    line: int | None = None


def estimate_tokens(text: str, chars_per_token: float) -> int:
    if not math.isfinite(chars_per_token) or chars_per_token <= 0:
        raise ValueError("chars_per_token must be a finite number > 0")
    return max(1, round(len(text) / chars_per_token)) if text else 0


def split_sentences(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip().lstrip("-*•> ").strip()
        if not stripped or stripped.startswith(("```", "#")):
            continue
        for part in re.split(r"(?<=[.!?])\s+", stripped):
            if part:
                out.append((lineno, part))
    return out


def normalize(sentence: str) -> str:
    return re.sub(r"\W+", " ", sentence.lower()).strip()


def lint(text: str, chars_per_token: float = 4.0) -> dict:
    findings: list[Finding] = []
    tokens = estimate_tokens(text, chars_per_token)

    # Vague wording (whole-word, case-insensitive), reported once per word.
    seen_vague: set[str] = set()
    for lineno, line in enumerate(text.splitlines(), start=1):
        for word in VAGUE["en"] + VAGUE["pt"]:
            if word in seen_vague:
                continue
            if re.search(rf"(?<!\w){re.escape(word)}(?!\w)", line, re.IGNORECASE):
                seen_vague.add(word)
                findings.append(Finding("info", "vague-term",
                                        f"'{word}' is subjective; say what measurable result you want.", lineno))

    # Shouted emphasis.
    shouts = [(i, m.group(0)) for i, line in enumerate(text.splitlines(), 1) for m in SHOUT.finditer(line)]
    if len(shouts) >= 3:
        findings.append(Finding("warn", "shouted-emphasis",
                                f"{len(shouts)} ALL-CAPS emphasis words. Recent models tend to over-apply them; "
                                "prefer one calm sentence with the reason.", shouts[0][0]))

    # Forced chain-of-thought: model-dependent, so informational.
    m = COT.search(text)
    if m:
        lineno = text[: m.start()].count("\n") + 1
        findings.append(Finding("info", "forced-cot",
                                f"'{m.group(0)}' found. Helps some non-reasoning models, can hurt or waste tokens "
                                "on reasoning models. Check the target model's reference.", lineno))

    # Missing output contract.
    if tokens > 25 and not FORMAT_HINT.search(text):
        findings.append(Finding("warn", "no-output-format",
                                "No output format mentioned (structure, length, schema, or an example)."))

    # Negative-only instructions.
    neg = len(NEGATION.findall(text))
    sentences = split_sentences(text)
    if sentences and neg >= 4 and neg / len(sentences) > 0.4:
        findings.append(Finding("info", "mostly-negative",
                                f"{neg} negations in {len(sentences)} sentences. State what to do, "
                                "then list the few real exclusions."))

    # Exact and near-duplicate sentences.
    seen: dict[str, int] = {}
    token_sets: list[tuple[int, set[str]]] = []
    for lineno, sentence in sentences:
        key = normalize(sentence)
        words = set(key.split())
        if len(words) < 6:
            continue
        if key in seen:
            findings.append(Finding("warn", "duplicate", f"Repeats line {seen[key]}.", lineno))
            continue
        seen[key] = lineno
        for other_line, other in token_sets:
            inter = len(words & other)
            union = len(words | other)
            if union and inter / union >= 0.8:
                findings.append(Finding("info", "near-duplicate", f"Very similar to line {other_line}.", lineno))
                break
        token_sets.append((lineno, words))

    # Possible conflicts (heuristic: both sides present somewhere in the text). Report the first line of each side
    # so a human can judge whether they really clash.
    for a, b, label in CONFLICT_PAIRS:
        ma = re.search(a, text, re.IGNORECASE)
        mb = re.search(b, text, re.IGNORECASE)
        if ma and mb:
            la = text[: ma.start()].count("\n") + 1
            lb = text[: mb.start()].count("\n") + 1
            where = f"line {la}" if la == lb else f"lines {la} and {lb}"
            findings.append(Finding("warn", "possible-conflict",
                                    f"Possible conflict: {label} ({where}). Verify in context and pick a "
                                    "precedence rule.", min(la, lb)))

    # Size hints.
    if tokens > 4000:
        findings.append(Finding("info", "long",
                                f"About {tokens} tokens (estimate). Move rarely-used material to on-demand files."))

    return {
        "estimated_tokens": tokens,
        "chars": len(text),
        "lines": text.count("\n") + 1 if text else 0,
        "findings": [asdict(f) for f in findings],
        "note": "Heuristic output. Token count is chars/ratio, not a tokenizer.",
    }


def read_input(path: str) -> str:
    if path == "-":
        data = sys.stdin.buffer.read(MAX_BYTES + 1)
    else:
        p = Path(path)
        if not p.is_file():
            raise FileNotFoundError(f"not a file: {path}")
        with p.open("rb") as fh:
            data = fh.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f"input larger than {MAX_BYTES} bytes")
    return data.decode("utf-8", errors="replace")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Heuristic prompt linter (offline, stdlib only).")
    ap.add_argument("path", help="file to lint, or - for stdin")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--chars-per-token", type=float, default=4.0,
                    help="ratio for the token estimate (default 4.0; ~3 for code, ~2.5 for CJK)")
    ap.add_argument("--strict", action="store_true", help="exit 1 when any warning is found")
    args = ap.parse_args(argv)

    if not math.isfinite(args.chars_per_token) or args.chars_per_token <= 0:
        print("error: --chars-per-token must be a finite number > 0", file=sys.stderr)
        return 2
    try:
        text = read_input(args.path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not text.strip():
        print("error: input is empty", file=sys.stderr)
        return 2

    report = lint(text, args.chars_per_token)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"~{report['estimated_tokens']} tokens (estimate) | {report['lines']} lines | {report['chars']} chars")
        if not report["findings"]:
            print("No heuristic findings. That does not prove the prompt is good; test it.")
        for f in report["findings"]:
            where = f" (line {f['line']})" if f["line"] else ""
            print(f"[{f['severity']}] {f['code']}{where}: {f['message']}")
    has_warn = any(f["severity"] == "warn" for f in report["findings"])
    return 1 if (args.strict and has_warn) else 0


if __name__ == "__main__":
    sys.exit(main())
