from __future__ import annotations

import json
import re
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any

SEVERITY_ORDER = {"style": 1, "medium": 2, "high": 3}
DEFAULT_LENGTH_DRIFT_THRESHOLD = 0.35

FENCED_CODE_RE = re.compile(r"```[\s\S]*?```", flags=re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
URL_RE = re.compile(r"https?://[^\s)\]>]+")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\([^\)]+\)")
BLOCKQUOTE_RE = re.compile(r"^>.*$", flags=re.MULTILINE)
NUMERIC_TOKEN_RE = re.compile(r"\b\d+(?:[.,]\d+)?%?\b")
FOOTNOTE_RE = re.compile(r"\[\^[^\]]+\]")
CITATION_RE = re.compile(r"\[(?:\d+(?:\s*,\s*\d+)*)\]")
QUOTED_TEXT_RE = re.compile(r'"[^"\n]{2,}"|“[^”\n]{2,}”|‘[^’\n]{2,}’')

PROTECTED_SPAN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("fenced_code", FENCED_CODE_RE),
    ("md_links", MD_LINK_RE),
    ("inline_code", INLINE_CODE_RE),
    ("urls", URL_RE),
    ("blockquotes", BLOCKQUOTE_RE),
    ("footnotes", FOOTNOTE_RE),
    ("citations", CITATION_RE),
    ("numbers", NUMERIC_TOKEN_RE),
    ("quotes", QUOTED_TEXT_RE),
)

INVARIANT_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = PROTECTED_SPAN_PATTERNS

PATTERN_DIAGNOSTICS: dict[str, dict[str, str]] = {
    "P01": {
        "reason": "This phrasing claims importance without showing why it matters.",
        "rewrite": "Replace the abstract importance claim with the concrete outcome, change, or metric.",
    },
    "P02": {
        "reason": "This leans on brand-name sources instead of explaining the relevant fact.",
        "rewrite": "Keep only the source detail that materially supports the sentence, or remove the list.",
    },
    "P03": {
        "reason": "Stacked participles add motion and emphasis without adding much information.",
        "rewrite": "Split the idea into direct sentences with explicit actors and actions.",
    },
    "P04": {
        "reason": "Promotional adjectives make the copy sound inflated or ad-like.",
        "rewrite": "Swap hype words for plain, verifiable description.",
    },
    "P05": {
        "reason": "Unnamed authorities make the claim sound vague and ungrounded.",
        "rewrite": "Name the source and claim directly, or remove the attribution.",
    },
    "P06": {
        "reason": "This uses a stock challenge-then-optimism template instead of a real status update.",
        "rewrite": "State the actual constraint and the next concrete step.",
    },
    "P07": {
        "reason": "These words cluster around common AI-style abstraction and filler.",
        "rewrite": "Choose plainer words and anchor the sentence in something specific.",
    },
    "P08": {
        "reason": "Indirect verbs like 'serves as' and 'stands as' add distance without clarity.",
        "rewrite": "Use direct constructions such as 'is', 'has', or a specific action verb.",
    },
    "P09": {
        "reason": "This contrast template is common in synthetic, over-shaped prose.",
        "rewrite": "State the real point directly without the setup phrase.",
    },
    "P10": {
        "reason": "The sentence relies on a polished three-item rhythm instead of natural phrasing.",
        "rewrite": "Keep only the items that matter, even if that leaves two or one.",
    },
    "P11": {
        "reason": "Rotating synonyms for the same thing makes the prose feel mechanically varied.",
        "rewrite": "Pick the clearest term and reuse it consistently.",
    },
    "P12": {
        "reason": "This creates a fake range where a direct list or statement would be clearer.",
        "rewrite": "Name the actual items or scope directly.",
    },
    "P13": {
        "reason": "Heavy em-dash use can create a dramatic, over-managed cadence.",
        "rewrite": "Use a period or comma unless the dash is doing real structural work.",
    },
    "P14": {
        "reason": "Bold formatting on ordinary words creates a templated emphasis pattern.",
        "rewrite": "Keep bold only when it improves scanning or meaning.",
    },
    "P15": {
        "reason": "Label-style bullets can read like generated template output when overused.",
        "rewrite": "Rewrite the bullet in plain list form or keep only the labels that help scanning.",
    },
    "P16": {
        "reason": "Heading case drifts into generic title-case formatting instead of the document's own style.",
        "rewrite": "Match the heading case that the rest of the document uses.",
    },
    "P17": {
        "reason": "Decorative emoji can feel generic or out of place in neutral documents.",
        "rewrite": "Remove the emoji unless the audience or brand clearly calls for it.",
    },
    "P18": {
        "reason": "Mixed quote styles often show up in stitched or overly processed text.",
        "rewrite": "Normalize quotes to the document's existing convention.",
    },
    "P19": {
        "reason": "This is a direct assistant-style conversational artifact rather than document prose.",
        "rewrite": "Remove the conversational filler entirely unless the user explicitly wants it.",
    },
    "P20": {
        "reason": "Knowledge-cutoff hedges weaken the sentence without adding useful evidence.",
        "rewrite": "Either support the claim with a source or say the point plainly.",
    },
    "P21": {
        "reason": "Exaggerated agreement makes the response sound sycophantic instead of grounded.",
        "rewrite": "Acknowledge the point neutrally or move straight to the substance.",
    },
    "P22": {
        "reason": "This padding phrase adds words without adding meaning.",
        "rewrite": "Compress the sentence to the shortest clear form.",
    },
    "P23": {
        "reason": "Stacked uncertainty words make the sentence feel evasive or machine-softened.",
        "rewrite": "Keep only the uncertainty that is actually warranted.",
    },
    "P24": {
        "reason": "The closing is optimistic but generic, without a concrete outcome.",
        "rewrite": "End on the specific result, risk, or next action.",
    },
}

PRESETS: dict[str, dict[str, Any]] = {
    "technical": {
        "name": "Technical",
        "description": "Prioritize clarity, precision, and direct system behavior over personality.",
        "focus": [
            "Prefer direct verbs, explicit actors, and measurable outcomes.",
            "Keep commands, versions, metrics, and links untouched.",
            "Remove hype before changing cadence.",
        ],
        "diagnostic_hint": "Ask whether the line would still work in an engineering note or incident review.",
    },
    "marketing": {
        "name": "Marketing",
        "description": "Keep persuasive intent, but trade hype for proof and concrete customer value.",
        "focus": [
            "Replace inflated claims with customer-facing outcomes.",
            "Keep momentum, but avoid ad-speak and empty superlatives.",
            "Favor specifics like time saved, conversion change, or user benefit.",
        ],
        "diagnostic_hint": "Ask whether the line still sells the point after you remove the puffed-up language.",
    },
    "essay": {
        "name": "Essay",
        "description": "Allow more cadence and voice, while removing canned pivots and abstract filler.",
        "focus": [
            "Keep the argument and tone intact.",
            "Let the rhythm vary naturally instead of following stock templates.",
            "Prefer precise observations over grand framing.",
        ],
        "diagnostic_hint": "Ask whether the sentence sounds like a person thinking on the page instead of a polished template.",
    },
    "team-update": {
        "name": "Team update",
        "description": "Keep status reporting crisp, factual, and accountable.",
        "focus": [
            "Lead with what changed, by how much, and what happens next.",
            "Cut assistant filler and management-speak.",
            "Keep bullets scannable and specific.",
        ],
        "diagnostic_hint": "Ask whether a teammate could skim the update and know the exact state of work.",
    },
}


class DeslopifyError(Exception):
    pass


@dataclass(frozen=True)
class Pattern:
    id: str
    name: str
    category: str
    severity: str
    signals: tuple[str, ...]
    ignore_case: bool = True
    explanation: str = ""
    rewrite_guidance: str = ""


@dataclass(frozen=True)
class Preset:
    key: str
    name: str
    description: str
    focus: tuple[str, ...]
    diagnostic_hint: str


@dataclass(frozen=True)
class ProtectedSpan:
    kind: str
    start: int
    end: int
    text: str


def _references_root() -> Any:
    return files("deslopify").joinpath("references")


def load_patterns() -> list[Pattern]:
    try:
        payload = json.loads(
            _references_root().joinpath("patterns.json").read_text(encoding="utf-8")
        )
    except FileNotFoundError as exc:
        raise DeslopifyError("failed to read packaged patterns.json") from exc
    except json.JSONDecodeError as exc:
        raise DeslopifyError(f"invalid JSON in patterns.json: {exc}") from exc

    patterns: list[Pattern] = []
    for row in payload:
        if not isinstance(row, dict):
            continue
        signals = row.get("signals")
        severity = row.get("severity")
        if not isinstance(signals, list) or severity not in SEVERITY_ORDER:
            continue
        diagnostics = PATTERN_DIAGNOSTICS.get(str(row.get("id", "")), {})
        patterns.append(
            Pattern(
                id=str(row.get("id", "")),
                name=str(row.get("name", "")),
                category=str(row.get("category", "")),
                severity=severity,
                signals=tuple(str(signal) for signal in signals),
                ignore_case=row.get("ignore_case") is not False,
                explanation=diagnostics.get("reason", ""),
                rewrite_guidance=diagnostics.get("rewrite", ""),
            )
        )

    if not patterns:
        raise DeslopifyError("no usable patterns found in patterns.json")

    return patterns


def load_preset(preset_name: str | None) -> Preset | None:
    if preset_name is None:
        return None

    key = preset_name.strip().lower()
    payload = PRESETS.get(key)
    if payload is None:
        choices = ", ".join(sorted(PRESETS))
        raise DeslopifyError(
            f"unknown preset '{preset_name}'. Expected one of: {choices}"
        )

    return Preset(
        key=key,
        name=str(payload["name"]),
        description=str(payload["description"]),
        focus=tuple(str(item) for item in payload["focus"]),
        diagnostic_hint=str(payload["diagnostic_hint"]),
    )


def preset_choices() -> list[str]:
    return sorted(PRESETS)


def load_text(path: str | Path) -> str:
    path = Path(path)
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise DeslopifyError(f"failed to read {path}: {exc}") from exc


def collect_protected_spans(text: str) -> list[ProtectedSpan]:
    spans: list[ProtectedSpan] = []
    for kind, pattern in PROTECTED_SPAN_PATTERNS:
        for match in pattern.finditer(text):
            spans.append(
                ProtectedSpan(
                    kind=kind,
                    start=match.start(),
                    end=match.end(),
                    text=match.group(0),
                )
            )
    spans.sort(key=lambda span: (span.start, span.end, span.kind))
    return spans


def protected_span_counts(text: str) -> dict[str, int]:
    counts = {kind: 0 for kind, _ in PROTECTED_SPAN_PATTERNS}
    for span in collect_protected_spans(text):
        counts[span.kind] += 1
    return counts


def mask_protected_spans(text: str) -> str:
    if not text:
        return text

    masked_chars = list(text)
    for span in collect_protected_spans(text):
        for idx in range(span.start, span.end):
            if masked_chars[idx] not in {"\n", "\r"}:
                masked_chars[idx] = " "
    return "".join(masked_chars)


def extract_invariants(text: str) -> dict[str, list[str]]:
    invariants: dict[str, list[str]] = {}
    for kind, pattern in INVARIANT_PATTERNS:
        invariants[kind] = [match.group(0) for match in pattern.finditer(text)]
    return invariants


def _hit_counts(hits: list[dict[str, Any]]) -> dict[str, int]:
    return {
        "high": sum(1 for hit in hits if hit["severity"] == "high"),
        "medium": sum(1 for hit in hits if hit["severity"] == "medium"),
        "style": sum(1 for hit in hits if hit["severity"] == "style"),
    }


def _category_counts(hits: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for hit in hits:
        counts[hit["category"]] = counts.get(hit["category"], 0) + 1
    return counts


def is_blocking(hits: list[dict[str, Any]], strict: bool) -> bool:
    blocking_levels = {"high", "medium"} if strict else {"high"}
    return any(hit["severity"] in blocking_levels for hit in hits)


def scan_text(
    text: str,
    patterns: list[Pattern],
    *,
    min_severity: str = "style",
    diagnostics: bool = False,
    preset: Preset | None = None,
    exclude_protected: bool = True,
) -> list[dict[str, Any]]:
    if min_severity not in SEVERITY_ORDER:
        choices = ", ".join(sorted(SEVERITY_ORDER, key=SEVERITY_ORDER.get))
        raise DeslopifyError(
            f"invalid min severity '{min_severity}'. Expected one of: {choices}"
        )

    working_text = mask_protected_spans(text) if exclude_protected else text
    original_lines = text.splitlines()
    working_lines = working_text.splitlines()
    min_level = SEVERITY_ORDER[min_severity]
    hits: list[dict[str, Any]] = []

    for line_number, original_line in enumerate(original_lines, start=1):
        working_line = (
            working_lines[line_number - 1]
            if line_number - 1 < len(working_lines)
            else ""
        )
        for pattern in patterns:
            if SEVERITY_ORDER[pattern.severity] < min_level:
                continue

            for signal in pattern.signals:
                flags = re.IGNORECASE if pattern.ignore_case else 0
                match = re.search(signal, working_line, flags=flags)
                if match is None:
                    continue

                hit = {
                    "line": line_number,
                    "column": match.start() + 1,
                    "end_column": match.end() + 1,
                    "id": pattern.id,
                    "name": pattern.name,
                    "category": pattern.category,
                    "severity": pattern.severity,
                    "signal": signal,
                    "snippet": original_line.strip(),
                }
                if diagnostics:
                    hit["explanation"] = pattern.explanation
                    hit["rewrite_guidance"] = pattern.rewrite_guidance
                    if preset is not None:
                        hit["preset_note"] = preset.diagnostic_hint
                hits.append(hit)
                break
    return hits


def count_pattern_hits(
    text: str,
    patterns: list[Pattern],
    *,
    exclude_protected: bool = True,
) -> int:
    return len(scan_text(text, patterns, exclude_protected=exclude_protected))


def lint_report(
    path: str | Path,
    *,
    strict: bool = False,
    min_severity: str = "style",
    diagnostics: bool = False,
    preset_name: str | None = None,
    exclude_protected: bool = True,
) -> dict[str, Any]:
    preset = load_preset(preset_name)
    patterns = load_patterns()
    text = load_text(path)
    hits = scan_text(
        text,
        patterns,
        min_severity=min_severity,
        diagnostics=diagnostics,
        preset=preset,
        exclude_protected=exclude_protected,
    )

    report: dict[str, Any] = {
        "path": str(Path(path)),
        "strict": strict,
        "blocking": is_blocking(hits, strict),
        "min_severity": min_severity,
        "exclude_protected": exclude_protected,
        "hits": hits,
        "counts": _hit_counts(hits),
        "category_counts": _category_counts(hits),
    }
    if preset is not None:
        report["preset"] = {
            "id": preset.key,
            "name": preset.name,
            "description": preset.description,
            "focus": list(preset.focus),
            "diagnostic_hint": preset.diagnostic_hint,
        }
    if diagnostics:
        report["protected_span_counts"] = protected_span_counts(text)
    return report


def evaluate_case(
    name: str,
    before: str,
    after: str,
    *,
    patterns: list[Pattern] | None = None,
    length_drift_threshold: float = DEFAULT_LENGTH_DRIFT_THRESHOLD,
    exclude_protected: bool = True,
) -> dict[str, Any]:
    active_patterns = patterns or load_patterns()
    details: list[str] = []
    invariant_failures: list[str] = []
    passed = True

    before_inv = extract_invariants(before)
    after_inv = extract_invariants(after)
    for key in before_inv:
        if before_inv[key] != after_inv[key]:
            passed = False
            invariant_failures.append(key)
            details.append(f"invariant mismatch: {key}")

    before_hits = count_pattern_hits(
        before, active_patterns, exclude_protected=exclude_protected
    )
    after_hits = count_pattern_hits(
        after, active_patterns, exclude_protected=exclude_protected
    )
    if after_hits > before_hits:
        passed = False
        details.append("pattern hits increased")
    elif before_hits > 0 and after_hits == before_hits:
        passed = False
        details.append("pattern hits unchanged")

    before_len = max(len(before), 1)
    length_ratio = abs(len(after) - len(before)) / before_len
    if length_ratio > length_drift_threshold:
        passed = False
        details.append(f"length drift too high ({length_ratio:.2%})")

    if not details:
        details.append("ok")

    return {
        "name": name,
        "passed": passed,
        "details": details,
        "invariant_failures": invariant_failures,
        "before_hits": before_hits,
        "after_hits": after_hits,
        "length_ratio": length_ratio,
    }


def check_report(
    before_path: str | Path,
    after_path: str | Path,
    *,
    preset_name: str | None = None,
    length_drift_threshold: float = DEFAULT_LENGTH_DRIFT_THRESHOLD,
    exclude_protected: bool = True,
) -> dict[str, Any]:
    preset = load_preset(preset_name)
    patterns = load_patterns()
    before = load_text(before_path)
    after = load_text(after_path)
    result = evaluate_case(
        Path(before_path).name,
        before,
        after,
        patterns=patterns,
        length_drift_threshold=length_drift_threshold,
        exclude_protected=exclude_protected,
    )
    result.update(
        {
            "before_path": str(Path(before_path)),
            "after_path": str(Path(after_path)),
            "length_drift_threshold": length_drift_threshold,
            "exclude_protected": exclude_protected,
        }
    )
    if preset is not None:
        result["preset"] = {
            "id": preset.key,
            "name": preset.name,
            "description": preset.description,
            "focus": list(preset.focus),
            "diagnostic_hint": preset.diagnostic_hint,
        }
    return result


def eval_report(
    fixtures_dir: str | Path,
    *,
    length_drift_threshold: float = DEFAULT_LENGTH_DRIFT_THRESHOLD,
    exclude_protected: bool = True,
) -> dict[str, Any]:
    fixtures_dir = Path(fixtures_dir)
    input_dir = fixtures_dir / "input"
    output_dir = fixtures_dir / "output"
    if not input_dir.is_dir() or not output_dir.is_dir():
        raise DeslopifyError("fixtures_dir must contain input/ and output/ directories")

    inputs = sorted(input_dir.glob("*.md"))
    if not inputs:
        raise DeslopifyError("no input fixtures found")

    patterns = load_patterns()
    results: list[dict[str, Any]] = []
    for input_file in inputs:
        output_file = output_dir / input_file.name
        if not output_file.exists():
            raise DeslopifyError(f"missing output fixture for {input_file.name}")
        results.append(
            evaluate_case(
                input_file.name,
                load_text(input_file),
                load_text(output_file),
                patterns=patterns,
                length_drift_threshold=length_drift_threshold,
                exclude_protected=exclude_protected,
            )
        )

    failures = [result for result in results if not result["passed"]]
    return {
        "fixtures_dir": str(fixtures_dir),
        "length_drift_threshold": length_drift_threshold,
        "exclude_protected": exclude_protected,
        "cases": results,
        "summary": {
            "total": len(results),
            "passed": len(results) - len(failures),
            "failed": len(failures),
        },
    }
