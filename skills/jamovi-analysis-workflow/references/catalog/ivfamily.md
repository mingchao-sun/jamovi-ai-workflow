# ivfamily 1.0.0

Instrumental Variables Family  (user, 9 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `iv` | IV Regression |
| `ivfirst` | First Stage and Weak Instruments |
| `ivover` | Overidentification and Endogeneity |
| `ivweak` | Weak-Instrument-Robust Inference |
| `ivcmp` | Compare IV Estimators |
| `ivlate` | Binary Instrument and LATE |
| `ivplaus` | Plausibly Exogenous Instruments |
| `shiftshare` | Shift-Share (Bartik) IV |
| `ivmte` | Marginal Treatment Effects |

## `iv`: IV Regression

Menu: IV > Estimation > IV Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `method` | List | 2sls | 2sls, liml, fuller, kclass, gmm | Estimator |
| `alpha` | Number | 1 | 0.. | Fuller alpha |
| `kvalue` | Number | 1 | 0.. | k |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showOls` | Bool | true |  | OLS comparison |
| `showFirst` | Bool | true |  | First-stage regressions |
| `showControls` | Bool | true |  | Show coefficients of controls |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivfirst`: First Stage and Weak Instruments

Menu: IV > Diagnostics > First Stage and Weak Instruments

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `showReduced` | Bool | true |  | Reduced form of the outcome on the excluded instruments |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivover`: Overidentification and Endogeneity

Menu: IV > Diagnostics > Overidentification and Endogeneity

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `suspects` | Variables |  | column: numeric | Instruments to test (also used as instruments) |
| `endogTest` | Variables |  | column: numeric | Regressors to test (also endogenous; empty = all) |
| `showEach` | Bool | true |  | Drop each instrument in turn |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivweak`: Weak-Instrument-Robust Inference

Menu: IV > Diagnostics > Weak-Instrument-Robust Inference

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `nullValue` | Number | 0 |  | Hypothesised coefficient (H0) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `gridWidth` | Number | 30 | 1.. | Grid half-width (in 2SLS standard errors) |
| `plot` | Bool | true |  | P-value plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivcmp`: Compare IV Estimators

Menu: IV > Estimation > Compare IV Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `alpha` | Number | 1 | 0.. | Fuller alpha |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showOls` | Bool | true |  | OLS |
| `showLiml` | Bool | true |  | LIML |
| `showFuller` | Bool | true |  | Fuller |
| `showGmm` | Bool | false |  | Two-step GMM (robust or cluster errors only) |
| `plot` | Bool | true |  | Forest plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivlate`: Binary Instrument and LATE

Menu: IV > Estimation > Binary Instrument and LATE

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treatment` | Variable |  | column: numeric/factor | Binary treatment (0/1) |
| `instrument` | Variable |  | column: numeric/factor | Binary instrument (0/1) |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `profile` | Variables |  | column: numeric | Covariates to compare across groups |
| `cluster` | Variable |  | column: factor/id/numeric | Cluster variable |
| `vce` | List | robust | classical, robust, cluster | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivplaus`: Plausibly Exogenous Instruments

Menu: IV > Diagnostics > Plausibly Exogenous Instruments

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `endog` | Variables |  | column: numeric | Endogenous regressors |
| `instruments` | Variables |  | column: numeric | Excluded instruments |
| `controls` | Variables |  | column: numeric/factor | Exogenous controls |
| `absorb` | Variables |  | column: factor/id/numeric | Absorbed fixed effects |
| `cluster` | Variables |  | column: factor/id/numeric | Cluster variables |
| `weights` | Variable |  | column: numeric | Weights |
| `vce` | List | classical | classical, robust, cluster, cluster2 | Standard errors |
| `small` | Bool | true |  | Small-sample corrections (t and F distributions) |
| `delta` | Number | 0 | 0.. | Direct effect of each instrument lies in [-delta, delta] |
| `ltzMean` | Number | 0 |  | LTZ prior mean of the direct effects |
| `ltzSd` | Number | 0 | 0.. | LTZ prior standard deviation (0 = no LTZ) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Plot of the bounds against delta |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `shiftshare`: Shift-Share (Bartik) IV

Menu: IV > Estimation > Shift-Share (Bartik) IV

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome (region level) |
| `endog` | Variable |  | column: numeric | Endogenous regressor (region level) |
| `region` | Variable |  | column: numeric/factor/id | Region |
| `sector` | Variable |  | column: numeric/factor/id | Sector (shock) |
| `share` | Variable |  | column: numeric | Exposure share (region by sector) |
| `shock` | Variable |  | column: numeric | Shock (sector level) |
| `controls` | Variables |  | column: numeric/factor | Controls (region level) |
| `weights` | Variable |  | column: numeric | Weights (region level) |
| `regionCluster` | Variable |  | column: numeric/factor/id | Region cluster (for example state) |
| `sectorCluster` | Variable |  | column: numeric/factor/id | Sector cluster (for example industry group) |
| `sumShares` | Bool | false |  | Control for the sum of the shares |
| `h0` | Number | 0 |  | Value of the coefficient under the null |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showStages` | Bool | true |  | First stage and reduced form |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `ivmte`: Marginal Treatment Effects

Menu: IV > Estimation > Marginal Treatment Effects

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Binary treatment (0/1) |
| `instruments` | Variables |  | column: numeric/factor | Instruments (excluded from the outcome) |
| `covs` | Variables |  | column: numeric/factor | Covariates (optional) |
| `cluster` | Variable |  | column: numeric/factor/id | Cluster (optional) |
| `degree` | Integer | 2 | 1..4 | Degree of the polynomial in the marginal treatment effect |
| `link` | List | probit | probit, logit | First stage (propensity score) |
| `nboot` | Integer | 300 | 50..5000 | Bootstrap samples |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `plot` | Bool | true |  | Marginal treatment effect plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
