# Regression discontinuity (rdfamily)

Identifying assumption: units just below and just above the cutoff are comparable; nothing else jumps at the cutoff; the running variable is not manipulated.

## Required diagnostics (run before interpreting `rd`)

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Manipulation of the running variable | `rddens` | no significant density jump at the cutoff; also look at the histogram | STOP. Report the jump. Offer donut-hole RD (drop units nearest the cutoff) as a sensitivity analysis only, and say the design is doubtful |
| Covariate balance and placebo outcomes at the cutoff | `rdcov` | pre-treatment covariates show no jump (expect about 1 in 20 to be significant by chance; look for a pattern) | Report which jump. If large or systematic, STOP: something else changes at the cutoff |
| Sample around the cutoff | `read_dataset` | enough observations on each side within the bandwidth; running variable not heavily rounded or discrete | If few mass points, say that local polynomial inference is unreliable and use `rdlr` (local randomization) |

## Main estimate

`rd` with the pre-specified kernel, polynomial order (1 by default; do not use high orders) and MSE-optimal bandwidth. Fuzzy design: give the treatment-received column and report the first stage jump (it must be clearly nonzero). Kink designs are a different estimand; say so.

## Robustness (list in the pre-specification)

- `rdsens`: bandwidth (half and double), polynomial order, kernel, placebo cutoffs. Placebo cutoffs should show no effect.
- `rdhonest`: confidence intervals that bound the curvature of the regression function.
- `rdlr`: local randomization inference in a narrow window; window selected by covariate balance.
- `rdcmp`: compare estimators side by side.

## Interpretation

- The effect is local: only for units at the cutoff. Do not extrapolate.
- Report the bandwidth, effective sample size on each side, the robust bias-corrected confidence interval (not only the conventional one).
- Multiple cutoffs (`rdmc`) give cutoff-specific and pooled effects; heterogeneity (`rdhte`) is exploratory unless pre-specified.
- Geographic boundaries (`rdgeo`): check balance along the boundary and that no other policy changes there.
