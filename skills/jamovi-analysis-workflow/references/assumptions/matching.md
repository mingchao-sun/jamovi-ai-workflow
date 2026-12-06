# Matching, weighting, doubly robust (matchfamily)

Identifying assumption: conditional on observed pre-treatment covariates, treatment is as good as random (unconfoundedness), and every covariate profile has a chance of both treatment and control (overlap). Neither is testable; sensitivity analysis is mandatory.

## Required diagnostics

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Overlap | `psmodel` | propensity score distributions overlap; few scores near 0 or 1 | Trim or restrict to the region of common support, state that the estimand changes, and record it |
| Covariate balance after matching or weighting | `balance` | standardised mean differences < 0.1 (0.25 at the loosest), variance ratios near 1 | Change the matching or weighting specification BEFORE looking at the outcome. If balance cannot be reached, STOP |
| Covariates are pre-treatment | ask the user | none is affected by treatment | Remove post-treatment variables (they bias the estimate) |
| Sensitivity to unobserved confounding | `sensobs`, and `sensfamily` (`ovb`, `robustinf`) | state how strong a hidden confounder must be to overturn the result | Report the number even if the answer is "not very strong" |

## Estimators

`nnmatch` (matching), `wtest` (IPW and doubly robust), `ebal` (entropy balancing; exact moment balance). `matchcmp` compares them. Choose the main one in the pre-specification. Report the estimand: ATT, ATE or ATC.

## Interpretation

State that the claim rests on unconfoundedness. Do not write "causal effect" without that qualifier. Report the sample after trimming and the matched sample size.
