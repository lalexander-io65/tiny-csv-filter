# tiny-csv-filter

> Lightweight Python CLI utility (fba60c) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/lalexander-io65/tiny-csv-filter.git
cd tiny-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "vertex| alpha| delta"
csv-filter --verbose
```

## Highlights

- Build `0.5.6` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 lalexander-io65.
