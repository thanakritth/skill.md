from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from deslopify import __version__
from deslopify.core import (
    DEFAULT_LENGTH_DRIFT_THRESHOLD,
    DeslopifyError,
    SEVERITY_ORDER,
    check_report,
    eval_report,
    lint_report,
    preset_choices,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="deslopify",
        description="Lint and validate deslopified Markdown rewrites.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)
    preset_options = preset_choices()
    severity_options = sorted(SEVERITY_ORDER, key=SEVERITY_ORDER.get)

    lint_parser = subparsers.add_parser(
        "lint", help="Scan a draft for AI-tell patterns."
    )
    lint_parser.add_argument("path", help="Path to the draft file to scan.")
    lint_parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )
    lint_parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat medium-severity patterns as blocking in addition to high.",
    )
    lint_parser.add_argument(
        "--min-severity",
        choices=severity_options,
        default="style",
        help="Only report patterns at or above this severity.",
    )
    lint_parser.add_argument(
        "--diagnostics",
        action="store_true",
        help="Explain why each hit was flagged and how to rewrite it.",
    )
    lint_parser.add_argument(
        "--preset",
        choices=preset_options,
        help="Apply preset-specific rewrite guidance.",
    )
    lint_parser.add_argument(
        "--include-protected",
        action="store_true",
        help="Also scan protected spans such as code, links, quotes, and citations.",
    )
    lint_parser.set_defaults(handler=_handle_lint)

    check_parser = subparsers.add_parser(
        "check", help="Validate one before/after rewrite pair."
    )
    check_parser.add_argument("before", help="Path to the original draft.")
    check_parser.add_argument("after", help="Path to the rewritten draft.")
    check_parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )
    check_parser.add_argument(
        "--preset",
        choices=preset_options,
        help="Attach preset guidance to the validation output.",
    )
    check_parser.add_argument(
        "--length-drift-threshold",
        type=float,
        default=DEFAULT_LENGTH_DRIFT_THRESHOLD,
        help="Maximum allowed length drift ratio. Defaults to 0.35.",
    )
    check_parser.add_argument(
        "--include-protected",
        action="store_true",
        help="Also count pattern hits inside protected spans.",
    )
    check_parser.set_defaults(handler=_handle_check)

    eval_parser = subparsers.add_parser("eval", help="Evaluate a fixtures directory.")
    eval_parser.add_argument(
        "fixtures_dir",
        help="Directory containing input/ and output/ fixture files.",
    )
    eval_parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format.",
    )
    eval_parser.add_argument(
        "--length-drift-threshold",
        type=float,
        default=DEFAULT_LENGTH_DRIFT_THRESHOLD,
        help="Maximum allowed length drift ratio. Defaults to 0.35.",
    )
    eval_parser.add_argument(
        "--include-protected",
        action="store_true",
        help="Also count pattern hits inside protected spans.",
    )
    eval_parser.set_defaults(handler=_handle_eval)

    return parser


def _print_json(payload: dict[str, object]) -> None:
    print(json.dumps(payload, indent=2))


def _print_lint_text(report: dict[str, object]) -> None:
    preset = report.get("preset")
    if isinstance(preset, dict):
        print(f"Preset: {preset['name']} - {preset['description']}")
        focus = preset.get("focus")
        if isinstance(focus, list) and focus:
            print(f"Focus: {focus[0]}")
        print()

    hits = report["hits"]
    if not isinstance(hits, list) or not hits:
        print("No AI-tell patterns detected.")
    else:
        print("AI-tell patterns detected:")
        for hit in hits:
            if not isinstance(hit, dict):
                continue
            print(
                f"- line {hit['line']}:{hit['column']} [{hit['severity']}] "
                f"{hit['id']} {hit['name']} -> {hit['snippet']}"
            )
            if "explanation" in hit:
                print(f"  Why: {hit['explanation']}")
            if "rewrite_guidance" in hit:
                print(f"  Rewrite: {hit['rewrite_guidance']}")
            if "preset_note" in hit:
                print(f"  Preset: {hit['preset_note']}")

    counts = report.get("counts")
    if isinstance(counts, dict):
        print(
            "\nCounts: "
            f"high={counts.get('high', 0)}, "
            f"medium={counts.get('medium', 0)}, "
            f"style={counts.get('style', 0)}"
        )

    protected_counts = report.get("protected_span_counts")
    if isinstance(protected_counts, dict):
        populated = [
            f"{key}={value}" for key, value in protected_counts.items() if value
        ]
        summary = ", ".join(populated) if populated else "none"
        print(f"Protected spans excluded: {summary}")

    if report.get("blocking"):
        gate = "high+medium" if report.get("strict") else "high"
        print(f"\nBlocking patterns found (gate: {gate}).", file=sys.stderr)


def _print_check_text(report: dict[str, object]) -> None:
    preset = report.get("preset")
    if isinstance(preset, dict):
        print(f"Preset: {preset['name']} - {preset['description']}")
        print()

    print("Deslopify rewrite check")
    status = "PASS" if report.get("passed") else "FAIL"
    print(
        f"- {status} hits {report['before_hits']}->{report['after_hits']}, "
        f"length drift {report['length_ratio']:.1%} "
        f"(limit {report['length_drift_threshold']:.1%})"
    )

    details = report.get("details")
    if isinstance(details, list) and details:
        print(f"- Details: {', '.join(str(item) for item in details)}")

    invariant_failures = report.get("invariant_failures")
    if isinstance(invariant_failures, list) and invariant_failures:
        print(f"- Invariants: {', '.join(str(item) for item in invariant_failures)}")

    if report.get("exclude_protected"):
        print("- Protected spans: excluded from hit counting")


def _print_eval_text(report: dict[str, object]) -> None:
    print("Deslopify fixture evaluation")
    for result in report.get("cases", []):
        if not isinstance(result, dict):
            continue
        status = "PASS" if result.get("passed") else "FAIL"
        details = result.get("details", [])
        detail_text = ", ".join(str(item) for item in details)
        print(
            f"- {status} {result['name']}: hits {result['before_hits']}->{result['after_hits']}, "
            f"length drift {result['length_ratio']:.1%}, details: {detail_text}"
        )
    print(json.dumps(report["summary"], indent=2))


def _handle_lint(args: argparse.Namespace) -> int:
    report = lint_report(
        args.path,
        strict=args.strict,
        min_severity=args.min_severity,
        diagnostics=args.diagnostics,
        preset_name=args.preset,
        exclude_protected=not args.include_protected,
    )
    if args.format == "json":
        _print_json(report)
    else:
        _print_lint_text(report)
    return 2 if report["blocking"] else 0


def _handle_check(args: argparse.Namespace) -> int:
    report = check_report(
        args.before,
        args.after,
        preset_name=args.preset,
        length_drift_threshold=args.length_drift_threshold,
        exclude_protected=not args.include_protected,
    )
    if args.format == "json":
        _print_json(report)
    else:
        _print_check_text(report)
    return 0 if report["passed"] else 2


def _handle_eval(args: argparse.Namespace) -> int:
    report = eval_report(
        args.fixtures_dir,
        length_drift_threshold=args.length_drift_threshold,
        exclude_protected=not args.include_protected,
    )
    if args.format == "json":
        _print_json(report)
    else:
        _print_eval_text(report)
    return 0 if report["summary"]["failed"] == 0 else 2


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        return args.handler(args)
    except DeslopifyError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
