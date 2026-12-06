# matchfamily 1.0.0

Matching and Weighting Family  (user, 7 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `psmodel` | Propensity Score and Overlap |
| `balance` | Covariate Balance |
| `wtest` | Weighting and Doubly Robust Estimators |
| `nnmatch` | Matching Estimators |
| `ebal` | Entropy Balancing |
| `matchcmp` | Compare Matching and Weighting Estimators |
| `sensobs` | Sensitivity to Unobserved Confounding |

## `psmodel`: Propensity Score and Overlap

Menu: Matching > Preparation > Propensity Score and Overlap

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `weights` | Variable |  | column: numeric | Sampling weights |
| `link` | List | logit | logit, probit | Propensity score model |
| `trim` | List | none | none, minmax, crump, custom | Trim observations by propensity score |
| `trimLo` | Number | 0.05 | 0..0.5 | Lower bound |
| `trimHi` | Number | 0.95 | 0.5..1 | Upper bound |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Propensity score distribution |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `balance`: Covariate Balance

Menu: Matching > Preparation > Covariate Balance

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `weights` | Variable |  | column: numeric | Sampling weights |
| `adjW` | Variable |  | column: numeric | Weights variable |
| `adjust` | List | ipw | none, ipw, ebal, var | Adjustment |
| `estimand` | List | ate | ate, att, atc, ato | Estimand |
| `link` | List | logit | logit, probit, cbps | Propensity score model |
| `moments` | List | m1 | m1, m2, m3 | Moments to balance (entropy balancing) |
| `denom` | List | auto | auto, pooled, treated, control | Standardise by |
| `stdBinary` | Bool | true |  | Standardise binary variables |
| `threshold` | Number | 0.1 | 0.001..5 | Balance threshold (absolute standardised difference) |
| `showMeans` | Bool | true |  | Group means |
| `showVr` | Bool | true |  | Variance ratio |
| `showKs` | Bool | true |  | Kolmogorov-Smirnov statistic |
| `plot` | Bool | true |  | Love plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `wtest`: Weighting and Doubly Robust Estimators

Menu: Matching > Estimation > Weighting and Doubly Robust Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `extra` | Variables |  | column: numeric/factor | Additional outcome-model covariates |
| `weights` | Variable |  | column: numeric | Sampling weights |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster variable |
| `estimand` | List | all | all, ate, att, atc, ato | Estimand |
| `doRa` | Bool | true |  | Regression adjustment (RA) |
| `doIpw` | Bool | true |  | Inverse probability weighting (IPW) |
| `doAipw` | Bool | true |  | Augmented IPW (AIPW) |
| `doIpwra` | Bool | true |  | IPW regression adjustment (IPWRA) |
| `link` | List | logit | logit, probit, cbps | Propensity score model |
| `trim` | List | none | none, minmax, crump, custom | Trim observations by propensity score |
| `trimLo` | Number | 0.05 | 0..0.5 | Lower bound |
| `trimHi` | Number | 0.95 | 0.5..1 | Upper bound |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showPom` | Bool | false |  | Potential-outcome means |
| `showWeights` | Bool | true |  | Weight diagnostics |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `nnmatch`: Matching Estimators

Menu: Matching > Estimation > Matching Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Matching covariates |
| `adjvars` | Variables |  | column: numeric/factor | Bias-adjustment covariates |
| `exact` | Variables |  | column: numeric/factor | Exact-match variables |
| `estimand` | List | all | all, ate, att, atc | Estimand |
| `k` | Integer | 1 | 1..50 | Number of neighbours |
| `metric` | List | maha | maha, ivar, eucl | Distance |
| `biasadj` | Bool | false |  | Bias adjustment (Abadie and Imbens 2011) |
| `caliper` | Number | 0 | 0.. | Caliper (distance units; 0 = none) |
| `varNn` | Integer | 2 | 1..20 | Neighbours for the variance estimate |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showMatches` | Bool | true |  | Matches per unit |
| `showBalance` | Bool | true |  | Balance after matching |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ebal`: Entropy Balancing

Menu: Matching > Estimation > Entropy Balancing

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `weights` | Variable |  | column: numeric | Sampling weights |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster variable |
| `estimand` | List | all | all, ate, att, atc | Estimand |
| `moments` | List | m1 | m1, m2, m3 | Moments to balance |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showPom` | Bool | false |  | Potential-outcome means |
| `showWeights` | Bool | true |  | Weight diagnostics |
| `showBalance` | Bool | true |  | Balance table |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `matchcmp`: Compare Matching and Weighting Estimators

Menu: Matching > Estimation > Compare Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `estimand` | List | all | all, ate, att, atc | Estimand |
| `link` | List | logit | logit, probit | Propensity score model |
| `doNaive` | Bool | true |  | Unadjusted difference in means |
| `doRa` | Bool | true |  | Regression adjustment (RA) |
| `doIpw` | Bool | true |  | Inverse probability weighting (IPW) |
| `doAipw` | Bool | true |  | Augmented IPW (AIPW) |
| `doIpwra` | Bool | true |  | IPW regression adjustment (IPWRA) |
| `doNn` | Bool | true |  | Nearest-neighbour matching |
| `doEbal` | Bool | true |  | Entropy balancing |
| `k` | Integer | 1 | 1..50 | Number of neighbours for matching |
| `biasadj` | Bool | true |  | Bias adjustment for matching |
| `moments` | List | m1 | m1, m2, m3 | Moments for entropy balancing |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Forest plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `sensobs`: Sensitivity to Unobserved Confounding

Menu: Matching > Sensitivity > Sensitivity to Unobserved Confounding

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `mode` | List | data | data, manual | Effect to assess |
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `estimand` | List | ate | ate, att, atc | Estimand |
| `link` | List | logit | logit, probit | Propensity score model |
| `mType` | List | rr | smd, rr, or_rare, or_common, hr_rare, hr_common | Effect measure |
| `mEst` | Number | 1.5 |  | Estimate |
| `mLo` | Number | 1.2 |  | Lower confidence limit |
| `mHi` | Number | 1.9 |  | Upper confidence limit |
| `doRosenbaum` | Bool | true |  | Rosenbaum bounds (matched pairs) |
| `k` | Integer | 1 | 1..10 | Matches per treated unit (Rosenbaum) |
| `gammaMax` | Number | 3 | 1.1..20 | Largest Gamma (Rosenbaum) |
| `gammaStep` | Number | 0.25 | 0.01..5 | Gamma step (Rosenbaum) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Plot of the p-value bounds |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
