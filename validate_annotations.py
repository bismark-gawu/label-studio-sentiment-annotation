"""Validate the annotation export structure, not subjective label accuracy."""
from pathlib import Path
import csv
import json
from collections import Counter

root = Path(__file__).resolve().parent
with (root / "data" / "annotations.csv").open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))
assert rows, "The export is empty"
required = {"annotation_id", "review", "sentiment", "annotator"}
assert required.issubset(rows[0]), "Required fields missing"
labels = Counter(row["sentiment"] for row in rows)
summary = {
    "exported_rows": len(rows),
    "labels": dict(labels),
    "label_percentages": {key: round(value / len(rows) * 100, 2) for key, value in labels.items()},
    "missing_reviews": sum(not row["review"].strip() for row in rows),
    "missing_labels": sum(not row["sentiment"].strip() for row in rows),
    "unique_review_texts": len({row["review"] for row in rows}),
    "unique_annotation_ids": len({row["annotation_id"] for row in rows}),
    "unique_annotator_ids": len({row["annotator"] for row in rows}),
}
assert set(labels).issubset({"Positive", "Negative"}), "Unexpected label"
assert summary["missing_reviews"] == 0, "Empty review"
assert summary["missing_labels"] == 0, "Empty label"
assert summary["unique_annotation_ids"] == len(rows), "Repeated annotation ID"
(root / "export_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
print("Structural checks passed. Label accuracy was not evaluated.")
