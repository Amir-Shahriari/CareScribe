# Evaluation report

**Ship gate: PASS**

- eval items: 1
- median seconds/draft: base 14.03s, tuned 13.03s (ratio 0.929, ceiling 1.15)
- regressions: none

| metric | base | tuned | Δ |
|---|---|---|---|
| format | 0.000 | 0.000 | – +0.000 |
| faithfulness | 0.000 | 1.000 | ▲ +1.000 |
| placeholder_integrity | 1.000 | 1.000 | – +0.000 |
| residual_clean | 1.000 | 1.000 | – +0.000 |

Ship gate: tuned ≥ base on every metric above, no regression on the regression set, and latency ratio ≤ 1.15.

## Train/test overlap

- median nearest-train similarity: 0.539
- p95: 0.539
- test targets above 0.6: 0 of 1

High overlap voids the scores above: a near-copy of a training target measures recall of the corpus, not capability.
