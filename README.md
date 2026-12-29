# ad-exchange-ml-lab

A practice lab for exploring machine learning product decisions in a mobile programmatic ad exchange, from problem framing to model evaluation and experiment design.

- Independent project, **not affiliated with or endorsed by BidMachine**. BidMachine Exchange is used only as a public reference product.
- **All data is synthetic.** Results are illustrative and do not describe any real exchange.

## Status

Repository and documentation only. The simulator, features, models and evaluation code are not implemented yet, so there are no results.

## Focus

1. **Main exercise: traffic shaping.** Estimate `P(valid bid received within the auction deadline | request, DSP)` and use it to decide which bid requests to send to which demand-side platform (DSP).
2. **Secondary exercise: dynamic floor pricing**, with its own assumptions and limitations.

Models are judged on model quality **and** business outcomes: gross profit, publisher revenue, fill rate, QPS (queries per second) and latency.

## Documentation

| Document | Contents |
|---|---|
| [Reference product](learning/01-product-selection.md) | Public information about the reference exchange, and hypothetical use cases |
| [Assumptions](docs/assumptions.md) | Synthetic-data and modeling assumptions, open decisions |
| [Metrics](docs/metrics.md) | Business and model metrics |
| [Decisions](docs/decisions.md) | Technical choices and alternatives |

## Structure

```text
learning/         Background notes
docs/             Assumptions, metrics, decisions
data/raw/         Generated synthetic data (not committed)
data/processed/   Feature tables (not committed)
src/simulator/    Synthetic auction generator
src/features/     Feature engineering
src/training/     Model training
src/evaluation/   Model and business evaluation
notebooks/        Exploration and explanations
models/           Trained models (not committed)
experiments/      Experiment configs and write-ups
tests/            pytest tests
```

## Installation

Requirements: [uv](https://docs.astral.sh/uv/). uv installs the Python version pinned in `.python-version` (3.12) if it is missing.

```bash
uv sync
```

**macOS and LightGBM:** LightGBM needs the OpenMP runtime. If `import lightgbm` fails with a `libomp.dylib` error, install it:

```bash
brew install libomp
```

Early experiments use scikit-learn, so this never blocks progress.

## Running the project

There is no pipeline to run yet. What works today:

```bash
uv run pytest        # environment smoke tests
uv run jupyter lab   # notebooks
```

Commands to generate data, train and evaluate will be added here when those steps are built.

## Reproducibility

- `uv.lock` pins exact dependency versions.
- Every random process takes an explicit seed (default `42`).
- Data and models are not committed; they will be regenerated from code and seeds.
