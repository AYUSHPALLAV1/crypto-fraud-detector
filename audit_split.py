"""Run from the repository root against locally acquired Elliptic exports."""
import csv
from collections import Counter
from pathlib import Path


def load(path):
    labels = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            tx = row["txid"].strip()
            label = row["binary_label"]
            if not tx or tx in labels or label not in ("0", "1"):
                raise ValueError(f"Invalid ID, duplicate or label in {path.name}")
            labels[tx] = label
    if not labels:
        raise ValueError("Empty split")
    return labels


def audit(folder):
    train = load(folder/"train_top80.csv")
    test = load(folder/"test_top80.csv")
    if train.keys() & test.keys():
        raise ValueError("Shared transaction IDs across splits")
    if (folder/"test_smote.csv").exists() and load(folder/"test_smote.csv") != test:
        raise ValueError("Test IDs or labels changed after resampling")
    return Counter(train.values()), Counter(test.values())


if __name__ == "__main__":
    print(audit(Path("backend/data")))
