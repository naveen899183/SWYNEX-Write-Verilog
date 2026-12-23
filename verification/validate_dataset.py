#!/usr/bin/env python3
"""Validate SWYNEX Task 02 practice CSV against the inferred Boolean function."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "original" / "practice-data.csv"
RESULTS = ROOT / "data" / "working" / "validation-results.csv"
LOG = ROOT / "verification" / "validation-run.txt"

BIT_FIELDS = ("reset", "enable", "input_a", "input_b")


def evaluate(row):
    """Evaluate the combinational Boolean function for validated binary fields."""
    values = {}
    for field in BIT_FIELDS:
        raw = row.get(field, "")
        if raw is None or str(raw).strip() == "":
            raise ValueError(f"missing required field: {field}")
        try:
            value = int(raw)
        except (TypeError, ValueError):
            raise ValueError(f"{field} must be 0 or 1; got {raw!r}")
        if value not in (0, 1):
            raise ValueError(f"{field} must be 0 or 1; got {value}")
        values[field] = value
    return (1 - values["reset"]) & values["enable"] & values["input_a"] & values["input_b"]


def main():
    lines = []
    pass_count = 0
    with SOURCE.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)

    lines.append(f"Loaded {len(rows)} original practice records.")
    if len(rows) != 16:
        raise SystemExit(f"Expected 16 records, found {len(rows)}.")

    for row in rows:
        expected = int(row["expected_output"])
        observed = evaluate(row)
        status = "PASS" if observed == expected else "FAIL"
        pass_count += status == "PASS"
        lines.append(
            f"{status} {row['case_id']}: expected={expected}, observed={observed}"
        )

    scenarios = [
        {
            "test_id": "T01",
            "test_case": "Normal input (original T08)",
            "row": {"reset": "0", "enable": "1", "input_a": "1", "input_b": "1"},
            "expected": "1",
            "expected_status": "accepted",
            "evidence": "Python reference-model check; normal input",
        },
        {
            "test_id": "T02",
            "test_case": "Missing input (synthetic; input_b blank)",
            "row": {"reset": "0", "enable": "1", "input_a": "1", "input_b": ""},
            "expected": "rejected",
            "expected_status": "rejected",
            "evidence": "Python input validation rejects missing input_b",
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation (synthetic; input_a=2)",
            "row": {"reset": "0", "enable": "1", "input_a": "2", "input_b": "1"},
            "expected": "rejected",
            "expected_status": "rejected",
            "evidence": "Python input validation rejects non-binary input_a",
        },
    ]

    output_rows = []
    for case in scenarios:
        try:
            value = evaluate(case["row"])
            observed = str(value)
            status = "accepted"
        except ValueError as exc:
            observed = "rejected"
            status = "rejected"
            lines.append(f"{case['test_id']} validation detail: {exc}")

        passed = status == case["expected_status"]
        lines.append(
            f"{'PASS' if passed else 'FAIL'} {case['test_id']}: "
            f"expected={case['expected']}, observed={observed}"
        )
        output_rows.append({
            "test_id": case["test_id"],
            "test_case": case["test_case"],
            "expected": case["expected"],
            "observed": observed,
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": case["evidence"],
        })

    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"],
        )
        writer.writeheader()
        writer.writerows(output_rows)

    summary = f"Original dataset: {pass_count}/{len(rows)} records match. "
    summary += f"Validation scenarios: {sum(r['pass_fail'] == 'PASS' for r in output_rows)}/3 passed."
    lines.append(summary)
    LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nResults written to: {RESULTS.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
