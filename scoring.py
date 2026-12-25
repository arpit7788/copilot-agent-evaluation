"""Score a graded retrieval-agent test set (synthetic demo)."""
import csv, sys
from collections import Counter

def items(value):
    return {part.strip() for part in (value or "").split(";") if part.strip()}

def score(rows):
    grades = Counter()
    completeness, precision = [], []
    for row in rows:
        expected, returned = items(row.get("expected_items")), items(row.get("returned_items"))
        overlap = expected & returned
        completeness.append(len(overlap) / len(expected) if expected else 1.0)
        precision.append(len(overlap) / len(returned) if returned else 1.0)
        grades[row.get("grade", "ungraded")] += 1
    n = len(rows) or 1
    return {
        "questions": len(rows),
        "mean_completeness": round(sum(completeness) / n, 3),
        "mean_precision": round(sum(precision) / n, 3),
        "silent_partial_rate": round(grades.get("partial_silent", 0) / n, 3),
        "grades": dict(sorted(grades.items())),
    }

def main(path="test-set-template.csv"):
    with open(path, newline="", encoding="utf-8-sig") as f:
        print(score(list(csv.DictReader(f))))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "test-set-template.csv")
