
import json
from pathlib import Path
from datetime import date

from src.extractor import extract_resume


BASE_DIR = Path(__file__).resolve().parent.parent
RESUME_DIR = BASE_DIR / "data" / "resumes"
GROUND_TRUTH_FILE = BASE_DIR / "data" / "expected" / "ground_truth.json"
RESULT_FILE = BASE_DIR / "results" / "evaluation.json"

AS_OF_DATE = date(2026, 12, 28)


def normalize(value):
    if isinstance(value, str):
        return " ".join(value.split()).casefold()
    return value


def evaluate():
    ground_truth = json.loads(
        GROUND_TRUTH_FILE.read_text(encoding="utf-8")
    )

    fields = ["name", "email", "total_years_experience", "skills"]

    correct = {field: 0 for field in fields}
    failures = []

    skill_tp = 0
    skill_fp = 0
    skill_fn = 0

    for filename, expected in ground_truth.items():
        resume_path = RESUME_DIR / filename
        text = resume_path.read_text(encoding="utf-8")

        actual = extract_resume(text, as_of=AS_OF_DATE)

        wrong_fields = []

        for field in fields:
            expected_value = expected[field]
            actual_value = actual[field]

            if field == "name":
                is_correct = normalize(expected_value) == normalize(actual_value)

            elif field == "email":
                is_correct = normalize(expected_value) == normalize(actual_value)

            elif field == "total_years_experience":
                is_correct = abs(expected_value - actual_value) < 0.01

            else:
                expected_set = set(expected_value)
                actual_set = set(actual_value)

                skill_tp += len(expected_set & actual_set)
                skill_fp += len(actual_set - expected_set)
                skill_fn += len(expected_set - actual_set)

                is_correct = expected_set == actual_set

            if is_correct:
                correct[field] += 1
            else:
                wrong_fields.append({
                    "field": field,
                    "expected": expected_value,
                    "actual": actual_value
                })

        if wrong_fields:
            failures.append({
                "resume": filename,
                "wrong_field_count": len(wrong_fields),
                "errors": wrong_fields
            })

    total = len(ground_truth)

    accuracy = {
        field: round(correct[field] / total * 100, 2)
        for field in fields
    }

    precision = (
        skill_tp / (skill_tp + skill_fp)
        if skill_tp + skill_fp else 0
    )

    recall = (
        skill_tp / (skill_tp + skill_fn)
        if skill_tp + skill_fn else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    failures.sort(
        key=lambda item: item["wrong_field_count"],
        reverse=True
    )

    report = {
        "evaluation_date": str(AS_OF_DATE),
        "total_resumes": total,
        "field_accuracy_percent": accuracy,
        "skills_metrics": {
            "precision": round(precision * 100, 2),
            "recall": round(recall * 100, 2),
            "f1_score": round(f1 * 100, 2),
            "true_positives": skill_tp,
            "false_positives": skill_fp,
            "false_negatives": skill_fn
        },
        "worst_5_failures": failures[:5]
    }

    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)

    RESULT_FILE.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print(json.dumps(report, indent=4))
    print(f"\nReport saved to: {RESULT_FILE}")


if __name__ == "__main__":
    evaluate()
