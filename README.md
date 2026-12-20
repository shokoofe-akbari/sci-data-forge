# Data Forge

Generate a reproducible synthetic CSV dataset and provenance manifest.

## Run (Python 3.12, standard library only)

```text
python forge.py demo --seed 42 --count 100
python -m unittest discover -v
```

## Sample identity

The CSV has a string `sample_id` column (for example, `seed-42-row-000001`).
Use it to join rows with derived features rather than joining by row order.
For the same seed, increasing the row count preserves IDs for existing rows.
The same seed intentionally regenerates the same sample IDs; do not combine
duplicate exports as independent samples. Schema 1.1 adds this column and records
its name in the provenance manifest.

## Scope

Do not vendor third-party datasets by default. A future catalog should record license, source, version and checksum.

Part of the public Scientific Dashboard portfolio project, demonstrated with synthetic data. Initial implementation is AI-assisted; automated tests are separate from authored contributions.
