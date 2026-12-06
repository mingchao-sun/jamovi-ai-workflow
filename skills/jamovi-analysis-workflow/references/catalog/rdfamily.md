# rdfamily 1.0.0

Regression Discontinuity Family  (user, 12 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `rd` | Regression Discontinuity |
| `rdmc` | RD Multiple Cutoffs |
| `rdgeo` | RD Geographic / Two-Score Boundary |
| `rddid` | RD Difference-in-Discontinuities |
| `rdhte` | RD Heterogeneous Treatment Effects |
| `rddens` | RD Density (Manipulation) Test |
| `rdcov` | RD Covariate Balance / Placebo Outcomes |
| `rdpower` | RD Power and Sample Size |
| `rdsens` | RD Robustness Checks |
| `rdhonest` | RD Honest Confidence Intervals |
| `rdlr` | RD Local Randomization |
| `rdcmp` | RD Compare Methods |

## `rd`: Regression Discontinuity

Menu: RDD > Estimation > Sharp / Fuzzy / Kink RD

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `treatment` | Variable |  | column: numeric/factor | Treatment received (fuzzy design, optional) |
| `covs` | Variables |  | column: numeric | Covariates (optional) |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (multiple cutoffs, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `kink` | Bool | false |  | Regression kink design (change in slope) |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `q` | Integer | 0 | 0..9 | Bias-correction order (0 = p + 1) |
| `bwselect` | List | mserd | mserd, msetwo, msesum, msecomb1, msecomb2, cerrd, certwo, cersum, cer… | Bandwidth selector |
| `hManual` | Number | 0 | 0.. | Manual bandwidth h (0 = automatic) |
| `bManual` | Number | 0 | 0.. | Manual bias bandwidth b (0 = same as h) |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `nnmatch` | Integer | 3 | 1.. | Nearest neighbors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `donut` | Number | 0 | 0.. | Donut hole radius |
| `plot` | Bool | true |  | RD plot |
| `plotBins` | List | esmv | esmv, es, qsmv, qs | Binning method |
| `plotOrder` | Integer | 4 | 1..10 | Global polynomial order for the plot |
| `plotWindow` | Bool | false |  | Restrict plot to the bandwidth window |

## `rdmc`: RD Multiple Cutoffs

Menu: RDD > Estimation > Multiple Cutoffs

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable (raw score) |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (cutoff faced by each observation) |
| `treatment` | Variable |  | column: numeric/factor | Treatment received (fuzzy design, optional) |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Cutoff-specific effects plot |

## `rdgeo`: RD Geographic / Two-Score Boundary

Menu: RDD > Estimation > Geographic / Two-Score

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treatment` | Variable |  | column: numeric/factor | Treatment indicator (0/1; polyline boundary) |
| `x1` | Variable |  | column: numeric | Coordinate / score 1 |
| `x2` | Variable |  | column: numeric | Coordinate / score 2 |
| `bx` | Variable |  | column: numeric | Boundary vertex, coordinate 1 (polyline) |
| `by` | Variable |  | column: numeric | Boundary vertex, coordinate 2 (polyline) |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `boundary` | List | polyline | polyline, both, either | Boundary |
| `c1` | Number | 0 |  | Cutoff for score 1 |
| `c2` | Number | 0 |  | Cutoff for score 2 |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `donut` | Number | 0 | 0.. | Donut hole radius |
| `plot` | Bool | true |  | Map of the sample |

## `rddid`: RD Difference-in-Discontinuities

Menu: RDD > Estimation > Diff-in-Discontinuities

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `period` | Variable |  | column: numeric/factor | Period (two values; the larger or later one is post) |
| `unit` | Variable |  | column: factor/id/numeric | Unit identifier (optional; panel differencing) |
| `cutoff` | Number | 0 |  | Cutoff |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |

## `rdhte`: RD Heterogeneous Treatment Effects

Menu: RDD > Estimation > Heterogeneous Effects (CATE)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `hte` | Variable |  | column: numeric/factor | Moderator (nominal = subgroups, continuous = linear interac… |
| `covs` | Variables |  | column: numeric | Efficiency covariates (optional) |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `q` | Integer | 0 | 0..9 | Bias-correction order (0 = p + 1) |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `bwJoint` | Bool | false |  | One joint bandwidth for all subgroups |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | hc3 | hc3, hc2, hc1, hc0 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Effects plot |

## `rddens`: RD Density (Manipulation) Test

Menu: RDD > Validity > Density Test

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `running` | Variable |  | column: numeric | Running variable |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (multiple cutoffs, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `p` | Integer | 2 | 1..6 | Local polynomial order |
| `q` | Integer | 0 | 0..8 | Bias-correction order (0 = p + 1) |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `fitselect` | List | unrestricted | unrestricted, restricted | Model for the bias-correction |
| `vce` | List | jackknife | jackknife, plugin | Variance estimator |
| `hManual` | Number | 0 | 0.. | Manual bandwidth (0 = automatic) |
| `plot` | Bool | true |  | Density plot |

## `rdcov`: RD Covariate Balance / Placebo Outcomes

Menu: RDD > Validity > Covariate Balance

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `covs` | Variables |  | column: numeric | Pre-determined covariates / placebo outcomes |
| `running` | Variable |  | column: numeric | Running variable |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (multiple cutoffs, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Standardized effects plot |

## `rdpower`: RD Power and Sample Size

Menu: RDD > Validity > RD Power and Sample Size

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `treatment` | Variable |  | column: numeric | Treatment received (fuzzy RD, optional) |
| `covs` | Variables |  | column: numeric | Covariates (optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `mode` | List | power | power, mde, sampsi | Calculate |
| `tau` | Number | 1 |  | Effect to detect (outcome units) |
| `alpha` | Number | 0.05 | 0.0001..0.5 | Significance level |
| `beta` | Number | 0.8 | 0.5..0.9999 | Target power |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |

## `rdsens`: RD Robustness Checks

Menu: RDD > Validity > Robustness Checks

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `treatment` | Variable |  | column: numeric/factor | Treatment received (fuzzy design, optional) |
| `covs` | Variables |  | column: numeric | Covariates (optional) |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (multiple cutoffs, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `p` | Integer | 1 | 0..8 | Local polynomial order |
| `bwselect` | List | mserd | mserd, msetwo, cerrd, certwo | Bandwidth selector |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `vce` | List | nn | nn, hc0, hc1, hc2, hc3 | Variance estimator |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `placeboCheck` | Bool | false |  | Placebo cutoffs table |
| `placeboFig` | Bool | false |  | Placebo cutoffs figure |
| `placeboCuts` | String |  |  | Placebo cutoffs (comma-separated, running-variable units) |
| `bwCheck` | Bool | false |  | Bandwidth sensitivity table |
| `bwFig` | Bool | false |  | Bandwidth sensitivity figure |
| `bwMult` | String | 0.5,0.75,1,1.25,1.5,2 |  | Bandwidth multipliers |
| `donutCheck` | Bool | false |  | Donut hole table |
| `donutFig` | Bool | false |  | Donut hole figure |
| `donutRadii` | String |  |  | Donut radii (comma-separated) |
| `polyCheck` | Bool | false |  | Polynomial order table |
| `polyFig` | Bool | false |  | Polynomial order figure |
| `polyOrders` | String | 1,2,3 |  | Polynomial orders |

## `rdhonest`: RD Honest Confidence Intervals

Menu: RDD > Alternative inference > Honest CIs

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `treatment` | Variable |  | column: numeric/factor | Treatment received (fuzzy design, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `M` | Number | 0 | 0.. | Smoothness bound M on the second derivative (0 = rule of th… |
| `optCriterion` | List | MSE | MSE, FLCI, OCT | Bandwidth criterion |
| `kernel` | List | triangular | triangular, epanechnikov, uniform | Kernel |
| `seMethod` | List | nn | nn, EHW | Standard errors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `hManual` | Number | 0 | 0.. | Manual bandwidth (0 = optimal) |

## `rdlr`: RD Local Randomization

Menu: RDD > Alternative inference > Local Randomization

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `covs` | Variables |  | column: numeric | Covariates for window selection (optional) |
| `cutVar` | Variable |  | column: numeric | Cutoff variable (multiple cutoffs, optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `windowMode` | List | manual | manual, auto | Window |
| `wLeft` | Number | 1 | 0.. | Window width, left of cutoff |
| `wRight` | Number | 1 | 0.. | Window width, right of cutoff |
| `statistic` | List | diffmeans | diffmeans, ksmirnov, ranksum | Test statistic |
| `polyOrder` | Integer | 0 | 0..4 | Polynomial adjustment order (0 = none) |
| `reps` | Integer | 1000 | 100..100000 | Randomizations |
| `nwindows` | Integer | 10 | 2..50 | Candidate windows (window selection) |
| `winTable` | Bool | false |  | Window selection table |
| `seed` | Integer | 1 | 1.. | Random seed |

## `rdcmp`: RD Compare Methods

Menu: RDD > Compare > Compare Methods

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `running` | Variable |  | column: numeric | Running variable |
| `treatment` | Variable |  | column: numeric/factor | Treatment received (fuzzy design, optional) |
| `covs` | Variables |  | column: numeric | Covariates (optional) |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster (optional) |
| `cutoff` | Number | 0 |  | Cutoff |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `cmpBw` | Bool | true |  | Other bandwidth selectors |
| `cmpKernel` | Bool | true |  | Other kernels |
| `cmpOrder` | Bool | true |  | Local quadratic (p = 2) |
| `cmpHonest` | Bool | true |  | Honest confidence interval |
| `cmpLocrand` | Bool | true |  | Local randomization (sharp design only) |
| `wLocrand` | Number | 0 | 0.. | Local randomization half-window (0 = main bandwidth) |
| `reps` | Integer | 1000 | 100..100000 | Randomizations |
| `seed` | Integer | 1 | 1.. | Random seed |
| `plot` | Bool | true |  | Comparison plot |
