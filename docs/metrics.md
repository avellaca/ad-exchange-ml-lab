# Metrics

A model is not "better" until both tables have been checked.

## Business outcomes

| Metric | Formula | Unit |
|---|---|---|
| Gross profit | net revenue − serving cost | USD |
| Publisher revenue | DSP spend − exchange net revenue | USD |
| Fill rate | filled opportunities / total opportunities | % |
| QPS | requests sent to DSPs / seconds | requests per second |
| Latency | p50, p95 and p99 of auction response time | ms |

where DSP spend = sum of winning CPM / 1000, and net revenue = DSP spend × take rate.

Because synthetic data has no real traffic rate, QPS is reported under an assumed arrival rate, together with the relative change in requests sent.

## Model quality

PR-AUC, ROC-AUC, log loss, Brier score and a calibration curve, on a time-based holdout.

## Comparisons

Report every policy against (a) sending everything and (b) a simple non-ML rule, such as historical bid rate by segment. The second shows whether ML adds anything.
