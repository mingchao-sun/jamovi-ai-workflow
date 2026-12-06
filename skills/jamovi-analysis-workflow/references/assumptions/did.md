# Difference-in-differences (didfamily)

Identifying assumption: parallel trends in the absence of treatment, no anticipation, stable composition, no spillovers to the comparison group.

## Required diagnostics

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Panel structure: units, periods, balance, treatment timing, never-treated and not-yet-treated groups | `didsetup` | no duplicate unit-time rows; treatment is absorbing (or you use `dcdh`); a clean comparison group exists | Fix coding first; do not run estimators on a malformed panel |
| Pre-trends | `didiag` and the event-study of the chosen estimator | pre-period coefficients near zero and jointly insignificant, but absence of significance is weak evidence: also read the confidence intervals | If pre-trends are present: STOP the causal claim. Run `didiag` HonestDiD to bound the effect under allowed violations and report the breakdown value |
| Heterogeneity-robust estimation when treatment is staggered | `didiag` Bacon decomposition | share of weight on "already-treated as control" comparisons is small, or the estimator used is robust | If TWFE is used with staggered timing and heterogeneous effects, do not report it alone; use `didcs`, `didsa`, `didbjs`, `didgardner`, `didstacked` or `didetwfe` |
| Anticipation | event-study leads | no effect before treatment starts | Shift the treatment date or drop the anticipation window; record as a deviation |

## Main estimate

- Two groups, two periods: `did22`.
- Staggered adoption: one robust estimator as the pre-specified main (`didcs` Callaway-Sant'Anna is the usual default; `didbjs` or `didgardner` are efficient under homogeneous trends), the others as robustness through `didcompare`.
- Treatment switching on and off: `dcdh`. Continuous dose: `dosedid`. Third difference: `dddcompare`.
- Cluster standard errors at the level of treatment assignment (typically the unit, or the state if policy varies by state). Few clusters (< 30–50): say so and prefer wild-bootstrap inference where offered.

## Robustness

Alternative comparison group (never-treated vs not-yet-treated), covariates (pre-treatment only), alternative estimators, dropping early adopters, placebo treatment dates, HonestDiD sensitivity.

## Interpretation

Report the estimand (ATT for which groups and periods, aggregated how: event-time, group, calendar). TWFE coefficients are not that estimand under staggered timing. A pre-trends test passing does not prove parallel trends after treatment.
