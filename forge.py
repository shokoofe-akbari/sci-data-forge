"""Deterministic synthetic datasets with explicit provenance."""
import argparse, csv, json, random
from pathlib import Path

def generate(directory, seed=42, count=100):
    if not 2 <= count <= 100_000:
        raise ValueError("count must be between 2 and 100000")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    path = directory / "experiment.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        out = csv.writer(handle)
        out.writerow(["sample_id", "group", "measurement", "note"])
        for i in range(count):
            group = i % 2
            out.writerow([f"seed-{seed}-row-{i + 1:06d}", "AB"[group], round(rng.gauss(group * 0.6, 1), 5),
                          ("control baseline", "treatment response")[group]])
    (directory / "manifest.json").write_text(json.dumps({
        "schema_version": "1.1", "sample_id_column": "sample_id", "origin": "synthetic", "seed": seed,
        "rows": count, "file": path.name, "independent_rows": True
    }, indent=2), encoding="utf-8")
    return path

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--count", type=int, default=100)
    a = p.parse_args()
    print(generate(a.directory, a.seed, a.count))
