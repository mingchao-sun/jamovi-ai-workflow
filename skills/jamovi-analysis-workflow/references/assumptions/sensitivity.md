# Sensitivity analysis (sensfamily)

Use after any selection-on-observables or quasi-experimental estimate. The purpose is to say how wrong the key assumption must be to change the conclusion. Report the answer whichever way it goes.

| Question | Analysis |
|---|---|
| How strong must an omitted confounder be to explain the estimate away? | `ovb` (robustness value, benchmarked against observed covariates), `robustinf` (ITCV, replacement of cases) |
| How much would the estimate move if selection on unobservables were as strong as on observables? | `oster` (coefficient stability; state delta and R-max assumptions) |
| Breakdown point under a relative-correlation restriction | `mpbreak` |
| Unconfoundedness with a tunable dependence | `tesens` |
| Placebo / negative-control outcomes | `negctrl` (an outcome the treatment cannot affect should show no effect; equivalence tests) |
| Dependence on the choice of controls | `speccurve` (report the whole curve, not the median alone) |
| Few observations driving the result | `dropobs` |
| Sample selection | `selbounds` (Lee and Manski bounds) |

Rules: choose the benchmark covariates and the R-max before running; report all runs; "robust" claims need the numbers, not adjectives. A specification curve shows variation across defensible choices; it is not a license to pick the favourable one.
