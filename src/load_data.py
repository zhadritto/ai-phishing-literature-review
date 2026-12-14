"""Validate the three archived Zenodo tables before any analysis."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ("guessing", "likely", "certain")
CLASSES = ("phishing", "legitimate")


def read_table(folder, name):
    with (folder / "raw" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load(folder=ROOT / "data"):
    for line in (folder / "SHA256SUMS").read_text().splitlines():
        checksum, path = line.split()
        if hashlib.sha256((folder / "raw" / Path(path).name).read_bytes()).hexdigest() != checksum:
            raise ValueError(f"Unexpected source file content: {path}")
    rows = read_table(folder, "accuracy_P2_by_class_confidence")
    sample, = [r for r in read_table(folder, "sample_after_exclusions") if r["set"] == "Phase 2"]
    alarms, = [r for r in read_table(folder, "false_alarms_by_phase") if r["phase"] == "Phase 2"]
    cells = {}
    for r in rows:
        key = r["email_class"], r["confidence"]
        n, correct = int(r["answers"]), int(r["events"])
        if key in cells or r["suppressed"] != "False" or not 0 <= correct <= n or n <= 0:
            raise ValueError(f"Invalid cell: {key}")
        cells[key] = n, correct
    if set(cells) != {(c, l) for c in CLASSES for l in LEVELS}:
        raise ValueError("Expected two classes and three confidence levels")
    for c in CLASSES:
        if sum(cells[c, l][0] for l in LEVELS) != int(sample[c]):
            raise ValueError("Class totals disagree")
    if sum(n for n, _ in cells.values()) != int(sample["answers"]):
        raise ValueError("Phase total mismatch")
    fp = sum(n - k for (c, _), (n, k) in cells.items() if c == "legitimate")
    if (alarms["suppressed"] != "False" or fp != int(alarms["events"])
            or alarms["answers"] != sample["legitimate"]):
        raise ValueError("False alarm counts disagree")
    return cells, int(sample["participants"])
