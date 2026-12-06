# scmfamily 1.0.0

Synthetic Control Family  (user, 11 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `scm` | Synthetic Control |
| `pensc` | Penalized Synthetic Control |
| `demsc` | Demeaned Synthetic Control |
| `ascm` | Augmented Synthetic Control |
| `enet` | Elastic-Net Synthetic Control |
| `bscm` | Bayesian Synthetic Control |
| `ife` | Interactive Fixed Effects (GSC) |
| `mc` | Matrix Completion |
| `sdid` | Synthetic Difference-in-Differences |
| `stagascm` | Staggered-Adoption Augmented Synthetic Control |
| `compare` | Compare Estimators |

## `scm`: Synthetic Control

Menu: SCM > Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `predictors` | Variables |  | column: numeric | Predictors (optional) |
| `placebo` | Bool | false |  | In-space placebo test |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `looCheck` | Bool | false |  | Leave-one-out table |
| `looFig` | Bool | false |  | Leave-one-out figure |
| `timingCheck` | Bool | false |  | Treatment timing table |
| `timingFig` | Bool | false |  | Treatment timing figure |
| `preLengthCheck` | Bool | false |  | Pre-period length table |
| `preLengthFig` | Bool | false |  | Pre-period length figure |
| `intimeCheck` | Bool | false |  | In-time placebo table |
| `intimeFig` | Bool | false |  | In-time placebo figure |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `optStarts` | Integer | 5 | 1..50 | Random starts for optimisation |
| `seed` | Integer | 1 | 1.. | Random seed |
| `timingOffsets` | String | -2,-1,1,2 |  | Timing offsets (years) |
| `preLengthDrops` | String | 0,2,4,6 |  | Pre-period years dropped |
| `intimeOffsets` | String | -6,-4,-2 |  | In-time placebo offsets (years before treatment) |
| `looSubset` | String |  |  | Leave-one-out subset (comma-separated; empty = all donors) |
| `predictorStat` | List | mean | mean, median, last | Predictor summary (pre-treatment) |
| `showHelp` | Bool | false |  | Method notes |
| `pValueMethod` | List | ratio | ratio, att | Permutation p-value statistic |
| `showGuide` | Bool | false |  | Data and setup guide |

## `pensc`: Penalized Synthetic Control

Menu: SCM > Penalized Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `lambda` | Number | 0.01 | 0.. | Penalty lambda |
| `conformal` | Bool | false |  | Conformal inference (Chernozhukov et al. 2021) |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `covWeight` | Number | 1 | 0.. | Covariate weight (relative to outcomes) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `demsc`: Demeaned Synthetic Control

Menu: SCM > Demeaned Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `conformal` | Bool | false |  | Conformal inference (Chernozhukov et al. 2021) |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `covWeight` | Number | 1 | 0.. | Covariate weight (relative to outcomes) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `ascm`: Augmented Synthetic Control

Menu: SCM > Augmented Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `treatedUnit` | Level |  |  | Treated unit |
| `extraTreated` | String |  |  | Additional treated units (comma-separated) |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `progfunc` | List | ridge | ridge, none | Outcome model |
| `scm` | Bool | true |  | Use synthetic control weights |
| `fixedeff` | Bool | false |  | Unit fixed effects (demean by pre-treatment mean) |
| `residualize` | Bool | false |  | Residualise covariates (instead of balancing them) |
| `lambdaAuto` | Bool | true |  | Choose the ridge penalty by cross-validation |
| `lambda` | Number | 1 | 0.. | Ridge penalty |
| `min1se` | Bool | true |  | Largest lambda within one SE of the CV minimum |
| `infType` | List | conformal | conformal, jackknife+, jackknife, none | Inference |
| `alpha` | Number | 0.05 | 0.001..0.5 | Significance level |
| `conformalType` | List | iid | iid, block | Conformal permutations |
| `nPerm` | Integer | 1000 | 10.. | Random permutations (iid) |
| `gridSize` | Integer | 50 | 5.. | Grid size for intervals |
| `seed` | Integer | 1 | 1.. | Random seed |
| `showPath` | Bool | false |  | Period-by-period path table |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `enet`: Elastic-Net Synthetic Control

Menu: SCM > Elastic-Net Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `enetAlpha` | Number | 0.5 | 0..1 | Elastic-net mixing alpha (0 ridge, 1 lasso) |
| `conformal` | Bool | false |  | Conformal inference (Chernozhukov et al. 2021) |
| `enetCV` | Bool | true |  | Choose alpha by cross-validation (0.1 to 0.9) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `bscm`: Bayesian Synthetic Control

Menu: SCM > Bayesian Synthetic Control

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `bayesDraws` | Number | 1000 | 200.. | Posterior draws (after burn-in equal to half) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `ife`: Interactive Fixed Effects (GSC)

Menu: SCM > Interactive Fixed Effects (GSC)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `nFactors` | Number | 1 | 1.. | Number of factors (r) |
| `conformal` | Bool | false |  | Conformal inference (Chernozhukov et al. 2021) |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `mc`: Matrix Completion

Menu: SCM > Matrix Completion

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `placebo` | Bool | true |  | Permutation (placebo) inference |
| `placeboPreRatio` | Number | 2 | 1.. | Pre-fit filter (max pre-RMSPE ratio) |
| `showPath` | Bool | false |  | Period-by-period table |
| `mcLambda` | Number | 0.1 | 0.. | Nuclear-norm penalty (relative) |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `sdid`: Synthetic Difference-in-Differences

Menu: SCM > Synthetic Difference-in-Differences

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `treatedUnit` | Level |  |  | Treated unit |
| `extraTreated` | String |  |  | Additional treated units (comma-separated) |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `estimator` | List | sdid | sdid, sc, did | Estimator |
| `seMethod` | List | placebo | placebo, bootstrap, jackknife, none | Standard error |
| `seReps` | Integer | 200 | 2.. | Replications (placebo and bootstrap) |
| `seed` | Integer | 1 | 1.. | Random seed |
| `showPath` | Bool | false |  | Period-by-period table |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `stagascm`: Staggered-Adoption Augmented Synthetic Control

Menu: SCM > Staggered Augmented SC

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatInd` | Variable |  | column: numeric/factor | Treatment indicator (1 = treated, 0 = not) |
| `adoption` | Variable |  | column: numeric | First treated period (optional, blank for never-treated) |
| `predictors` | Variables |  | column: numeric | Covariates (optional) |
| `fixedeff` | Bool | true |  | Unit fixed effects |
| `timeCohort` | Bool | false |  | Aggregate units by adoption time (time cohorts) |
| `nuAuto` | Bool | true |  | Choose nu automatically |
| `nu` | Number | 0.5 | 0..1 | Pooling parameter nu |
| `lambda` | Number | 0 | 0.. | Ridge penalty on weights |
| `nLeadsAll` | Bool | true |  | Estimate all post-treatment periods |
| `nLeads` | Integer | 10 | 1.. | Post-treatment periods to estimate |
| `nLagsAll` | Bool | true |  | Balance all pre-treatment periods |
| `nLags` | Integer | 10 | 1.. | Pre-treatment periods to balance |
| `infType` | List | bootstrap | bootstrap, jackknife, none | Inference |
| `nBoot` | Integer | 1000 | 10.. | Bootstrap replications |
| `alpha` | Number | 0.05 | 0.001..0.5 | Significance level |
| `seed` | Integer | 1 | 1.. | Random seed |
| `showWeights` | Bool | false |  | Donor weights table |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |

## `compare`: Compare Estimators

Menu: SCM > Compare Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `unit` | Variable |  | column: factor/id | Unit |
| `time` | Variable |  | column: numeric/factor/id | Time |
| `treatedUnit` | Level |  |  | Treated unit |
| `treatmentTime` | Number | 2000 | 0.. | First treated period |
| `donorExclude` | String |  |  | Exclude donors (comma-separated) |
| `cmpScm` | Bool | true |  | Synthetic Control (classic) |
| `cmpPen` | Bool | false |  | Penalized |
| `cmpDem` | Bool | true |  | Demeaned |
| `cmpAscm` | Bool | true |  | Augmented (ridge) |
| `cmpEnet` | Bool | false |  | Elastic-Net |
| `cmpBscm` | Bool | false |  | Bayesian |
| `cmpIfe` | Bool | false |  | Interactive Fixed Effects |
| `cmpMc` | Bool | false |  | Matrix Completion |
| `cmpSdid` | Bool | true |  | SDID |
| `inference` | Bool | false |  | Method-specific uncertainty |
| `lambda` | Number | 0.01 | 0.. | Penalized, penalty lambda |
| `nFactors` | Integer | 1 | 1.. | Interactive fixed effects, number of factors |
| `mcLambda` | Number | 0.1 | 0.0001..1 | Matrix completion, nuclear-norm penalty (relative) |
| `bayesDraws` | Integer | 1000 | 200.. | Bayesian, posterior draws |
| `optStarts` | Integer | 5 | 1.. | Synthetic control, random starts |
| `seed` | Integer | 1 |  | Random seed |
| `showPath` | Bool | false |  | Period-by-period table |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showHelp` | Bool | false |  | Method notes |
