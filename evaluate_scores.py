"""Evaluate one frozen score per held-out transaction."""
import argparse
import csv
import json
from pathlib import Path
from sklearn.metrics import average_precision_score, confusion_matrix, f1_score
from audit_split import audit, load


def evaluate(folder, predictions):
    audit(folder)
    labels = load(folder / "test_top80.csv")
    if len(set(labels.values())) != 2:
        raise ValueError("Both classes required")
    scores = {}
    with predictions.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            key = row["txid"].strip()
            score = float(row["score"])
            if key in scores or not 0 <= score <= 1:
                raise ValueError("Duplicate ID or invalid score")
            scores[key] = score
    if scores.keys() != labels.keys():
        raise ValueError("Prediction IDs must match the held-out set exactly")
    y = [int(labels[k]) for k in scores]
    p = list(scores.values())
    predicted = [int(s >= .5) for s in p]
    return dict(n=len(y), positives=sum(y), prevalence=sum(y)/len(y),
                average_precision=float(average_precision_score(y, p)),
                f1_at_half=float(f1_score(y, predicted, zero_division=0)),
                confusion=confusion_matrix(y, predicted, labels=[0, 1]).tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("--folder", type=Path, default=Path("backend/data"))
    args = parser.parse_args()
    print(json.dumps(evaluate(args.folder, args.predictions), indent=2))
