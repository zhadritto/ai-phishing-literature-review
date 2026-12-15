"""Rebuild all five numeric tables and both figures."""
import csv
from src.load_data import ROOT, load
from src.metrics import analyze
from src.plots import draw


def main():
    cells, people = load()
    results = analyze(cells)
    out = ROOT / "data" / "processed"
    out.mkdir(exist_ok=True)
    for name, rows in results.items():
        with (out / f"{name}.csv").open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k: f"{v:.4f}" if isinstance(v, float) else v for k, v in row.items()})
    draw(results, ROOT / "reports" / "figures")
    print(f"Phase 2: {people} participants, {sum(n for n, _ in cells.values())} judgments")
    for row in results["metrics"]:
        print(f"{row['metric']}: {row['percent']:.2f}%")
    for name, value in results["signal_detection"][0].items():
        print(name, "undefined" if value is None else f"{value:.4f}")


if __name__ == "__main__":
    main()
