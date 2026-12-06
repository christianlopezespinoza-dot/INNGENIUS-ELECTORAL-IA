"""CLI for inngenius-code-checker.

Usage
-----
inngenius-check file <path> [--threshold N] [--json]
inngenius-check dir  <path> [--threshold N] [--json] [--pattern GLOB]
"""

import argparse
import json
import sys
from pathlib import Path

from .checker import CodeChecker


def _print_result(result, as_json: bool) -> None:
    if as_json:
        data = {
            "file": result.file_path,
            "passed": result.passed,
            "score": result.score,
            "issues": [
                {
                    "rule_id": i.rule_id,
                    "message": i.message,
                    "severity": i.severity.value,
                    "line": i.line,
                }
                for i in result.issues
            ],
        }
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    status = "✅ PASS" if result.passed else "❌ FAIL"
    print(f"\n{status}  {result.file_path}  (score: {result.score:.1f})")
    for issue in result.issues:
        line_info = f" line {issue.line}" if issue.line else ""
        print(f"  [{issue.severity.value}] {issue.rule_id}{line_info}: {issue.message}")


def _print_report(report, as_json: bool) -> None:
    if as_json:
        data = {
            "total_files": report.total_files,
            "passed_files": report.passed_files,
            "failed_files": report.failed_files,
            "average_score": report.average_score,
            "results": [
                {
                    "file": r.file_path,
                    "passed": r.passed,
                    "score": r.score,
                    "issues": [
                        {
                            "rule_id": i.rule_id,
                            "message": i.message,
                            "severity": i.severity.value,
                            "line": i.line,
                        }
                        for i in r.issues
                    ],
                }
                for r in report.results
            ],
        }
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return

    for r in report.results:
        _print_result(r, as_json=False)

    print(
        f"\n── Resumen ──────────────────────────────\n"
        f"  Archivos analizados : {report.total_files}\n"
        f"  Pasaron             : {report.passed_files}\n"
        f"  Fallaron            : {report.failed_files}\n"
        f"  Puntuación promedio : {report.average_score:.1f}\n"
    )


def cmd_file(args) -> int:
    checker = CodeChecker(max_score_threshold=args.threshold)
    result = checker.check_file(args.path)
    _print_result(result, args.json)
    return 0 if result.passed else 1


def cmd_dir(args) -> int:
    checker = CodeChecker(max_score_threshold=args.threshold)
    report = checker.check_directory(
        args.path,
        pattern=args.pattern,
        recursive=not args.no_recursive,
    )
    _print_report(report, args.json)
    return 0 if report.failed_files == 0 else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="inngenius-check",
        description="Analizador estático de código para INNGENIUS Electoral IA.",
    )
    parser.add_argument(
        "--version", action="version", version="inngenius-code-checker 0.1.0"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # --- file ---
    p_file = sub.add_parser("file", help="Analizar un archivo Python.")
    p_file.add_argument("path", type=Path, help="Ruta al archivo .py")
    p_file.add_argument(
        "--threshold",
        type=float,
        default=70.0,
        metavar="N",
        help="Puntuación mínima para pasar (default: 70).",
    )
    p_file.add_argument(
        "--json", action="store_true", help="Salida en formato JSON."
    )
    p_file.set_defaults(func=cmd_file)

    # --- dir ---
    p_dir = sub.add_parser("dir", help="Analizar un directorio de archivos Python.")
    p_dir.add_argument("path", type=Path, help="Ruta al directorio.")
    p_dir.add_argument(
        "--threshold",
        type=float,
        default=70.0,
        metavar="N",
        help="Puntuación mínima para pasar (default: 70).",
    )
    p_dir.add_argument(
        "--pattern",
        default="*.py",
        metavar="GLOB",
        help="Patrón de archivos (default: *.py).",
    )
    p_dir.add_argument(
        "--no-recursive",
        action="store_true",
        help="No buscar en subdirectorios.",
    )
    p_dir.add_argument(
        "--json", action="store_true", help="Salida en formato JSON."
    )
    p_dir.set_defaults(func=cmd_dir)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
