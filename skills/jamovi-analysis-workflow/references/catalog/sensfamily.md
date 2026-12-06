# sensfamily 1.0.0

Sensitivity Analysis Family  (user, 9 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `ovb` | Omitted Variable Bias (Robustness Value) |
| `oster` | Coefficient Stability (Oster) |
| `robustinf` | Robustness of Inference (ITCV and RIR) |
| `negctrl` | Negative-Control Outcomes (Placebo and Equivalence Tests) |
| `mpbreak` | Breakdown Frontier (Relative Correlation Restriction) |
| `speccurve` | Specification Curve (Robustness to the Choice of Controls) |
| `dropobs` | Influence of a Few Observations |
| `tesens` | Sensitivity to Unconfoundedness (c-Dependence) |
| `selbounds` | Selection Bounds (Lee and Manski) |

## `ovb`: Omitted Variable Bias (Robustness Value)

Menu: Sensitivity > Regression > Omitted Variable Bias

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `bench` | Variables |  | column: numeric/factor | Benchmark covariates |
| `weights` | Variable |  | column: numeric | Weights |
| `q` | Number | 100 | 1..200 | Reduce the estimate by (%) |
| `direction` | List | reduce | reduce, increase | Confounder pushes the estimate |
| `kd` | String | 1, 2, 3 |  | Multiples of the benchmark strength |
| `h0` | Number | 0 |  | Null value of the treatment effect |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Contour plot |
| `plotStat` | List | estimate | estimate, t | Contours show |
| `plotLim` | Number | 0.4 | 0.05..1 | Largest partial R2 on the axes |
| `plotExtreme` | Bool | false |  | Extreme-scenario plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `oster`: Coefficient Stability (Oster)

Menu: Sensitivity > Regression > Coefficient Stability

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment |
| `covs` | Variables |  | column: numeric/factor | Controls |
| `rmaxType` | List | multiple | multiple, value | Maximum R2 (Rmax) is |
| `rmax` | Number | 1.3 | 0.01.. | Rmax (multiple or value) |
| `delta` | Number | 1 |  | Delta (relative importance of unobservables) |
| `beta0` | Number | 0 |  | Target value of the treatment coefficient |
| `plot` | Bool | true |  | Plot delta against Rmax |
| `boot` | Bool | false |  | Bootstrap confidence intervals |
| `bootReps` | Integer | 500 | 50..5000 | Number of bootstrap replications |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `robustinf`: Robustness of Inference (ITCV and RIR)

Menu: Sensitivity > Regression > Robustness of Inference

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `mode` | List | data | data, manual | Coefficient to assess |
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Tested variable |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `mEst` | Number | 0.5 |  | Estimate |
| `mSe` | Number | 0.2 |  | Standard error |
| `mN` | Integer | 300 | 10.. | Number of observations |
| `mK` | Integer | 3 | 0.. | Number of other covariates in the model |
| `nu` | Number | 0 |  | Value of the coefficient tested (null) |
| `tails` | List | two | two, one | Test |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `negctrl`: Negative-Control Outcomes (Placebo and Equivalence Tests)

Menu: Sensitivity > Regression > Negative-Control Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcomes` | Variables |  | column: numeric | Negative-control outcomes |
| `mainOutcome` | Variable |  | column: numeric | Main outcome (for comparison) |
| `treat` | Variable |  | column: numeric/factor | Treatment |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `margin` | Number | 0.2 | 0.001..5 | Equivalence margin (standard deviations of each outcome) |
| `level` | Number | 5 | 0.1..50 | Significance level (%) |
| `adjust` | List | holm | holm, bonferroni, none | Multiple-testing adjustment |
| `plot` | Bool | true |  | Plot of standardised estimates |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `mpbreak`: Breakdown Frontier (Relative Correlation Restriction)

Menu: Sensitivity > Regression > Breakdown Frontier

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric | Variable of interest |
| `covs` | Variables |  | column: numeric/factor | Controls to compare with |
| `fixed` | Variables |  | column: numeric/factor | Other controls (always included) |
| `beta0` | Number | 0 |  | Value of the coefficient in the conclusion |
| `cbar` | String | 0, 0.5, 1 |  | Values of the correlation bound c |
| `cset` | Number | 1 | 0..1 | Correlation bound c for the identified set |
| `plot` | Bool | true |  | Breakdown frontier plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `speccurve`: Specification Curve (Robustness to the Choice of Controls)

Menu: Sensitivity > Regression > Specification Curve

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment |
| `fixed` | Variables |  | column: numeric/factor | Always-included controls |
| `opt` | Variables |  | column: numeric/factor | Optional controls |
| `se` | List | classical | classical, robust | Standard errors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `maxSpecs` | Integer | 2048 | 16..8192 | Largest number of specifications |
| `seed` | Integer | 1234 |  | Random seed (when sampling) |
| `plot` | Bool | true |  | Specification curve |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dropobs`: Influence of a Few Observations

Menu: Sensitivity > Regression > Dropping Observations

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Variable of interest |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `maxFrac` | Number | 5 | 0.1..50 | Largest share of the sample that may be dropped (%) |
| `plot` | Bool | true |  | Plot of the estimate as observations are dropped |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `tesens`: Sensitivity to Unconfoundedness (c-Dependence)

Menu: Sensitivity > Treatment effects > Unconfoundedness (c-Dependence)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Binary treatment |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `stat` | List | ate | ate, atet | Treatment effect |
| `cgrid` | Integer | 40 | 5..200 | Number of values of c in the grid |
| `doBreakdown` | Bool | true |  | Breakdown point |
| `breakdown` | Number | 0 |  | Value in the conclusion |
| `nodes` | Integer | 100 | 20..300 | Number of interpolation nodes |
| `showCref` | Bool | true |  | Reference values of c |
| `plot` | Bool | true |  | Plot of the bounds |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `selbounds`: Selection Bounds (Lee and Manski)

Menu: Sensitivity > Treatment effects > Selection Bounds

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome (missing if not observed) |
| `treat` | Variable |  | column: numeric/factor | Binary treatment |
| `select` | Variable |  | column: numeric/factor | Selection indicator (optional) |
| `covs` | Variables |  | column: factor/numeric | Discrete covariates for tighter bounds (optional) |
| `manski` | Bool | false |  | Manski worst-case bounds |
| `support` | List | observed | observed, user | Support of the outcome |
| `yLow` | Number | 0 |  | Lowest possible value |
| `yHigh` | Number | 1 |  | Highest possible value |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `se` | List | analytic | analytic, bootstrap | Standard errors of the Lee bounds |
| `reps` | Integer | 200 | 50..5000 | Bootstrap replications |
| `seed` | Integer | 1234 |  | Random seed |
| `plot` | Bool | true |  | Plot of the bounds |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
