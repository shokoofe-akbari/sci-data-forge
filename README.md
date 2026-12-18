# Data Forge

Generate a reproducible synthetic CSV dataset and provenance manifest.

## Run (Python 3.12, standard library only)

```text
python forge.py demo --seed 42 --count 100
python -m unittest discover -v
```

## Scope

Do not vendor third-party datasets by default. A future catalog should record license, source, version and checksum.

Part of the private Scientific Dashboard prototype. Initial implementation is AI-assisted; automated tests are separate from authored contributions.
