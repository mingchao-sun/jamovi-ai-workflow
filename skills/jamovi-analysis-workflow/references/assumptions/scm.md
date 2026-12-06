# Synthetic control and panel-factor methods (scmfamily, synthcontrol)

Identifying assumption: a weighted combination of untreated units reproduces the treated unit's counterfactual path; no spillovers; no anticipation; treated unit is not an extreme outlier relative to the donors.

## Required diagnostics

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Pre-treatment fit | `scm` (pre-treatment RMSPE, gap plot) | pre-period gap is small relative to the post-period effect and no visible trend in the gap | STOP if fit is poor. Try `demsc`, `ascm` or `pensc` (bias correction or penalty) and say the simple method failed |
| Placebo (permutation) inference | `scm` placebo-in-space | ratio of post/pre RMSPE of the treated unit ranks at or near the top; report the permutation p-value (1/number of units is the floor) | With few donors, say the smallest attainable p-value |
| Donor pool | donor weights | weights not concentrated on one implausible unit; donors not affected by the intervention | Exclude contaminated donors and record the reason before looking at results |
| Leave-one-out and placebo-in-time | rerun `scm` | result stable | Report instability |

## Estimators

Single treated unit: `scm`, `pensc`, `demsc`, `ascm`, `enet`, `bscm`. Several treated units, same timing: `sdid`, `ife` (interactive fixed effects), `mc` (matrix completion). Staggered: `stagascm`. `compare` runs several for comparison; the pre-specified main stays the main.

## Interpretation

Few treated units mean inference is by permutation, not by conventional standard errors. State the number of donors, the pre-period length, and the predictors used. The effect is for the treated unit(s) only.
