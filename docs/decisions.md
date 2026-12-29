# Decisions

Each entry: the choice, why, and the alternatives.

## 1. Traffic shaping first, floors second
- **Why:** observable yes/no label, clear cost trade-off, good ground for calibration.
- **Alternatives:** floors first (richer economics, but censored data and strategic bidders); both equally (less depth in each).
- **Rationale:** start where the label is cleanest and a mistake is easier to measure and roll back.

## 2. Synthetic data, about 100,000 opportunities
- **Why:** no private data, fast iteration, known ground truth.
- **Alternatives:** public auction datasets (e.g. iPinYou: older, display-focused, different auction mechanics); millions of rows (slower, little extra learning).
- **Limitation:** supports reasoning about mechanisms; it does not show real-world lift.

## 3. uv with a lock file, Python 3.12
- **Why:** one tool for environment and versions; reproducible; 3.12 has mature support across these libraries.
- **Alternatives:** pip + venv (no lock by default), conda (heavier), Poetry (slower, similar).

## 4. Parquet files queried with DuckDB
- **Why:** SQL over files with no server; columnar and typed; works with Pandas.
- **Alternatives:** CSV (no types, slower), PostgreSQL or a warehouse (infrastructure we do not need).

## 5. scikit-learn first, LightGBM second
- **Why:** a logistic regression baseline is explainable; gradient boosting is a common strong choice for tabular data.
- **Alternatives:** XGBoost, CatBoost (comparable); neural networks (more tuning, harder to explain, little benefit at this size).
- **Risk:** LightGBM needs `libomp` on macOS. scikit-learn's `HistGradientBoostingClassifier` is the fallback.

## 6. Installable packages under `src/`
- **Why:** notebooks and tests import the same code without path hacks.
- **Alternatives:** loose scripts (copy-paste drift), one `ad_exchange_lab` package (cleaner naming, more nesting).
- **Trade-off:** top-level names like `features` are generic; acceptable in a small lab.

## 7. No services, dashboard or orchestration
- **Why:** the goal is understanding, with minimal setup.
- **Alternatives:** MLflow, Airflow, an API or a UI. None is needed at this scale.
