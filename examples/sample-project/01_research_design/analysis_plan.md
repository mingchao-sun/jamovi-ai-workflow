# Analysis plan and record: Effect of a scholarship on later earnings (sample report)

Written 2026-12-06 when the report was built. In quick mode there is no pre-registration step; this file records what was done and why.

## Method

Sharp regression discontinuity, cutoff 0 on score x. Diagnostics first (density test, balance of age), then local linear RD with a triangular kernel and MSE-optimal bandwidth.

## Analyses in order

| Run | Analysis | Purpose |
|---|---|---|
| 1 | rdfamily::rddens | diagnostic: density / manipulation test |
| 2 | rdfamily::rdcov | diagnostic: covariate balance (age) |
| 3 | rdfamily::rd | main specification |
