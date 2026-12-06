# Randomised experiments (expfamily)

Identifying assumption: assignment is random; no differential attrition; no interference between units (or it is designed for).

## Required diagnostics

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Balance on baseline covariates | `exbalance` | few differences beyond chance; joint test not rejected | Report; adjust for covariates (pre-specified) rather than drop units. If assignment seems non-random, STOP and ask how it was done |
| Attrition | `exbalance` attrition part | attrition is similar across arms and unrelated to treatment | Report bounds with `exlee` (Lee) or `exbounds` (worst case). Do not present the complete-case estimate alone |
| Compliance | ask the user | assignment equals receipt, or analysed as intention-to-treat | For non-compliance use IV (`ivfamily`, `ivlate`) and name the estimand |

## Main estimate

`exeffect`, as pre-specified: difference in means or covariate-adjusted, with block/strata fixed effects as designed and cluster-robust errors at the level of randomisation.

## Additions

- Small samples or unusual assignment: `exri` randomization inference.
- Several outcomes: `exmht` multiple-testing adjustment; declare the family of outcomes beforehand.
- Factorial designs: `exfact`. Subgroups: `exsub` (pre-specified subgroups only; others are exploratory).
- `expower` is for planning; do not compute "observed power" after the fact.

## Interpretation

ITT is the policy-relevant effect of offering treatment. Report confidence intervals, not only p-values. Non-significant does not mean no effect; use the interval and power.
