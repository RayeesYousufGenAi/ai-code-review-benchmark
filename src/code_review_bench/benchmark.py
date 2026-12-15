"""Static & pattern-based baseline reviewer + Precision/Recall/F1 evaluator."""

from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class CodeReviewCase:
    case_id: str
    language: str
    snippet: str
    expected_findings: tuple[str, ...]


def baseline_review(snippet: str) -> set[str]:
    """Deterministic baseline static reviewer for educational benchmark fixtures."""
    findings: set[str] = set()
    if re.search(r"SELECT\s+.+\+\s*\w+|f[\"']SELECT\s+.*\{", snippet, re.IGNORECASE):
        findings.add("sql_injection")
    if re.search(r"\beval\s*\(|\bexec\s*\(", snippet):
        findings.add("code_injection")
    if re.search(r"(api_key|password|secret)\s*=\s*[\"'][^\"']{6,}[\"']", snippet, re.IGNORECASE):
        findings.add("hardcoded_secret")
    if re.search(r"except\s*:\s*pass\b", snippet):
        findings.add("silent_exception")
    if re.search(r"shell\s*=\s*True", snippet):
        findings.add("command_injection")
    return findings


def score_reviewer(cases: list[CodeReviewCase], predicted_by_case: dict[str, set[str]]) -> dict[str, float]:
    tp = fp = fn = 0
    for case in cases:
        expected = set(case.expected_findings)
        predicted = set(predicted_by_case.get(case.case_id, set()))
        tp += len(expected & predicted)
        fp += len(predicted - expected)
        fn += len(expected - predicted)
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    return {
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }
