#!/usr/bin/env python3
"""Validate the files required for a final, reproducible benchmark submission."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_CASES = [f"case-{i:02d}" for i in range(1, 13)]
REQUIRED_MATRIX_COLUMNS = {
    "case_id", "title", "resource", "category", "cwe",
    "cis_aws_foundations", "expected_issue",
}
REQUIRED_NORMALIZED_COLUMNS = {
    "Scanner", "Case ID", "Scanner rule ID", "Reported title", "File",
    "Expected issue", "Detection classification",
}


def fail(message):
    print(f"FAIL: {message}")
    return 1


def main():
    errors = []
    benchmark = ROOT / "benchmark"
    actual_dirs = sorted(path for path in benchmark.glob("case-*") if path.is_dir())
    actual_case_numbers = [path.name.split("-", 2)[1] for path in actual_dirs]
    if actual_case_numbers != [f"{i:02d}" for i in range(1, 13)]:
        errors.append(f"expected 12 numbered case directories, found {[path.name for path in actual_dirs]}")

    for case_dir in actual_dirs:
        for filename in ("vulnerable.tf", "secure.tf", "metadata.yaml"):
            path = case_dir / filename
            if not path.is_file() or path.stat().st_size == 0:
                errors.append(f"missing or empty {path.relative_to(ROOT)}")

    matrix_path = ROOT / "docs/benchmark-matrix.csv"
    try:
        with matrix_path.open(newline="", encoding="utf-8") as handle:
            matrix_rows = list(csv.DictReader(handle))
        if set(matrix_rows[0]) != REQUIRED_MATRIX_COLUMNS:
            errors.append("benchmark matrix columns do not match the required schema")
        if [row["case_id"] for row in matrix_rows] != EXPECTED_CASES:
            errors.append("benchmark matrix does not contain cases 01 through 12 in order")
    except (OSError, IndexError, KeyError) as exc:
        errors.append(f"cannot read benchmark matrix: {exc}")

    for relative in (
        "docs/tool-versions.txt",
        "results/checkov/checkov-raw.json",
        "results/trivy/all.json",
        "results/kics/results.json",
        "results/normalized/normalized-findings.csv",
        "results/normalized/comparison-summary.md",
    ):
        path = ROOT / relative
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"missing or empty {relative}")

    normalized_path = ROOT / "results/normalized/normalized-findings.csv"
    try:
        with normalized_path.open(newline="", encoding="utf-8") as handle:
            normalized_rows = list(csv.DictReader(handle))
        if not normalized_rows:
            errors.append("normalized findings CSV contains no rows")
        elif not REQUIRED_NORMALIZED_COLUMNS.issubset(normalized_rows[0]):
            errors.append("normalized findings CSV is missing required columns")
    except (OSError, IndexError) as exc:
        errors.append(f"cannot read normalized findings: {exc}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(f"PASS: {len(EXPECTED_CASES)} benchmark cases and normalized evidence are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())

