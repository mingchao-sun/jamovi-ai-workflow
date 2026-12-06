# jmv 28.17.0.0

Analyses bundled with jamovi  (bundled, 28 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `descriptives` | Descriptives |
| `ttestIS` | Independent Samples T-Test |
| `ttestPS` | Paired Samples T-Test |
| `ttestOneS` | One Sample T-Test |
| `anovaOneW` | One-Way ANOVA |
| `anova` | ANOVA |
| `anovaRM` | Repeated Measures ANOVA |
| `ancova` | ANCOVA |
| `mancova` | MANCOVA |
| `anovaNP` | One-Way ANOVA (Non-parametric) |
| `anovaRMNP` | Repeated Measures ANOVA (Non-parametric) |
| `corrMatrix` | Correlation Matrix |
| `corrPart` | Partial Correlation |
| `linReg` | Linear Regression |
| `logRegBin` | Binomial Logistic Regression |
| `logRegMulti` | Multinomial Logistic Regression |
| `logRegOrd` | Ordinal Logistic Regression |
| `propTest2` | Proportion Test (2 Outcomes) |
| `propTestN` | Proportion Test (N Outcomes) |
| `contTables` | Contingency Tables |
| `contTablesPaired` | Paired Samples Contingency Tables |
| `logLinear` | Log-Linear Regression |
| `reliability` | Reliability Analysis |
| `pca` | Principal Component Analysis |
| `efa` | Exploratory Factor Analysis |
| `cfa` | Confirmatory Factor Analysis |
| `empty` | Results |
| `weights` | Weights |

## `descriptives`: Descriptives

Menu: Exploration > Descriptives

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric/factor/id | Variables |
| `splitBy` | Variables | null | column: factor | Split by |
| `freq` | Bool | false |  | Frequency tables |
| `freqTotal` | Bool | false |  | Total row |
| `freqGroupTotals` | Bool | false |  | Group totals |
| `freqPc` | Bool | true |  | Percentage of total |
| `freqCumPc` | Bool | true |  | Cumulative percentage |
| `desc` | List | columns | rows, columns | Descriptives |
| `hist` | Bool | false |  | Histogram |
| `dens` | Bool | false |  | Density |
| `bar` | Bool | false |  | Bar plot |
| `barCounts` | Bool | false |  | Counts |
| `box` | Bool | false |  | Box plot |
| `violin` | Bool | false |  | Violin |
| `dot` | Bool | false |  | Data |
| `dotType` | List | jitter | jitter, stack |  |
| `boxMean` | Bool | false |  | Mean |
| `boxLabelOutliers` | Bool | true |  | Label outliers |
| `qq` | Bool | false |  | Q-Q plot |
| `n` | Bool | true |  | N |
| `missing` | Bool | true |  | Missing |
| `mean` | Bool | true |  | Mean |
| `median` | Bool | true |  | Median |
| `mode` | Bool | false |  | Mode |
| `sum` | Bool | false |  | Sum |
| `sd` | Bool | true |  | Standard deviation |
| `variance` | Bool | false |  | Variance |
| `range` | Bool | false |  | Range |
| `min` | Bool | true |  | Minimum |
| `max` | Bool | true |  | Maximum |
| `se` | Bool | false |  | Standard error |
| `ci` | Bool | false |  | Confidence Interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `iqr` | Bool | false |  | IQR |
| `skew` | Bool | false |  | Skewness |
| `kurt` | Bool | false |  | Kurtosis |
| `sw` | Bool | false |  | Shapiro-Wilk |
| `pcEqGr` | Bool | false |  | Cut points for |
| `pcNEqGr` | Integer | 4 | 2..10 | Cut point values |
| `pc` | Bool | false |  | Percentile |
| `pcValues` | String | 25,50,75 |  | Percentile values |
| `extreme` | Bool | false |  | Extreme values |
| `extremeN` | Integer | 5 | 1..20 | Number of extreme values |

## `ttestIS`: Independent Samples T-Test

Menu: T-Tests > Independent Samples T-Test

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Dependent Variables |
| `group` | Variable |  | column: factor | Grouping Variable |
| `students` | Bool | true |  | Student's |
| `bf` | Bool | false |  | Bayes factor |
| `bfPrior` | Number | 0.707 | 0.01..2 | Prior width |
| `welchs` | Bool | false |  | Welch's |
| `mann` | Bool | false |  | Mann-Whitney U |
| `hypothesis` | List | different | different, oneGreater, twoGreater | Alternative hypothesis |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q plot |
| `eqv` | Bool | false |  | Homogeneity test |
| `meanDiff` | Bool | false |  | Mean difference |
| `ci` | Bool | false |  | Confidence Interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `effectSize` | Bool | false |  | Effect Size |
| `ciES` | Bool | false |  | Confidence Interval |
| `ciWidthES` | Number | 95 | 50..99.9 | Confidence level |
| `desc` | Bool | false |  | Descriptives Table |
| `plots` | Bool | false |  | Descriptives Plots |
| `miss` | List | perAnalysis | perAnalysis, listwise | Missing values |

## `ttestPS`: Paired Samples T-Test

Menu: T-Tests > Paired Samples T-Test

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `pairs` | Pairs |  | column: numeric | Paired Variables |
| `students` | Bool | true |  | Student's test |
| `bf` | Bool | false |  | Bayes factor |
| `bfPrior` | Number | 0.707 | 0.5..2 | Prior width |
| `wilcoxon` | Bool | false |  | Wilcoxon signed rank test |
| `hypothesis` | List | different | different, oneGreater, twoGreater | Alternative hypothesis |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q Plot |
| `meanDiff` | Bool | false |  | Mean difference |
| `ci` | Bool | false |  | Confidence Interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `effectSize` | Bool | false |  | Effect Size |
| `ciES` | Bool | false |  | Confidence Interval |
| `ciWidthES` | Number | 95 | 50..99.9 | Confidence level |
| `desc` | Bool | false |  | Descriptives Table |
| `plots` | Bool | false |  | Descriptives Plots |
| `miss` | List | perAnalysis | perAnalysis, listwise | Missing values |

## `ttestOneS`: One Sample T-Test

Menu: T-Tests > One Sample T-Test

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Dependent Variables |
| `students` | Bool | true |  | Student's test |
| `bf` | Bool | false |  | Bayes factor |
| `bfPrior` | Number | 0.707 | 0.5..2 | Prior width |
| `wilcoxon` | Bool | false |  | Wilcoxon signed rank test |
| `testValue` | Number | 0 |  | Test Value |
| `hypothesis` | List | dt | dt, gt, lt | Alternative hypothesis |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q Plot |
| `meanDiff` | Bool | false |  | Mean difference |
| `ci` | Bool | false |  | Confidence Interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `effectSize` | Bool | false |  | Effect size |
| `ciES` | Bool | false |  | Confidence Interval |
| `ciWidthES` | Number | 95 | 50..99.9 | Confidence level |
| `desc` | Bool | false |  | Descriptives Table |
| `plots` | Bool | false |  | Descriptives Plots |
| `miss` | List | perAnalysis | perAnalysis, listwise | Missing values |
| `mann` | Bool | false |  |  |

## `anovaOneW`: One-Way ANOVA

Menu: ANOVA > One-Way ANOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `deps` | Variables |  | column: numeric | Dependent Variables |
| `group` | Variable |  | column: factor | Grouping Variable |
| `welchs` | Bool | true |  | Don't assume equal (Welch's) |
| `fishers` | Bool | false |  | Assume equal (Fisher's) |
| `miss` | List | perAnalysis | perAnalysis, listwise | Missing values exclusion method |
| `desc` | Bool | false |  | Descriptives table |
| `descPlot` | Bool | false |  | Descriptives plots |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q Plot |
| `eqv` | Bool | false |  | Homogeneity test |
| `phMethod` | List | none | none, gamesHowell, tukey | Post-Hoc Tests |
| `phMeanDif` | Bool | true |  | Mean difference |
| `phSig` | Bool | true |  | Report significance |
| `phTest` | Bool | false |  | Test results (t and df) |
| `phFlag` | Bool | false |  | Flag significant comparisons |

## `anova`: ANOVA

Menu: ANOVA > ANOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent Variable |
| `factors` | Variables | null | column: factor | Fixed Factors |
| `effectSize` | NMXList | null | eta, partEta, omega | Effect Size |
| `modelTest` | Bool | false |  | Overall model test |
| `modelTerms` | Terms | null |  | Model Terms |
| `ss` | List | 3 | 1, 2, 3 | Sum of squares |
| `homo` | Bool | false |  | Homogeneity test |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q Plot |
| `contrasts` | Array | null |  | Contrasts |
| `postHoc` | Terms | null |  | Post Hoc Tests |
| `postHocCorr` | NMXList | ["tukey"] | none, tukey, scheffe, bonf, holm | Correction |
| `postHocES` | NMXList | [] | d | Effect size |
| `postHocEsCi` | Bool | false |  | Confidence Interval |
| `postHocEsCiWidth` | Number | 95 | 50..99.9 | Confidence level |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmPlotData` | Bool | false |  | Observed scores |
| `emmPlotError` | List | ci | none, ci, se | Error bars |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence interval width |
| `residsOV` | Output |  |  | Residuals |

## `anovaRM`: Repeated Measures ANOVA

Menu: ANOVA > Repeated Measures ANOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `rm` | Array | [{"label": "RM Factor 1", "le… |  | Repeated Measures Factors |
| `rmCells` | Array | null |  | Repeated Measures Cells |
| `bs` | Variables | null | column: factor | Between Subject Factors |
| `cov` | Variables | null | column: numeric | Covariates |
| `effectSize` | NMXList | null | eta, partEta, ges, omega | Effect Size |
| `depLabel` | String | Dependent |  |  |
| `rmTerms` | Terms | null |  | Model Terms |
| `bsTerms` | Terms | null |  | Model Terms |
| `ss` | List | 3 | 2, 3 | Sum of squares |
| `spherTests` | Bool | false |  | Sphericity tests |
| `spherCorr` | NMXList | ["none"] | none, GG, HF | Sphericity corrections |
| `leveneTest` | Bool | false |  | Homogeneity test |
| `qq` | Bool | false |  | Q-Q Plot |
| `contrasts` | Array | null |  | Contrasts |
| `postHoc` | Array | null |  | Post Hoc Tests |
| `postHocCorr` | NMXList | ["tukey"] | none, tukey, scheffe, bonf, holm | Corrections |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `emmPlotData` | Bool | false |  | Observed scores |
| `emmPlotError` | List | ci | none, ci, se | Error bars |
| `groupSumm` | Bool | false |  | Group summary |

## `ancova`: ANCOVA

Menu: ANOVA > ANCOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent Variable |
| `factors` | Variables | null | column: factor | Fixed Factors |
| `covs` | Variables | null | column: numeric | Covariates |
| `effectSize` | NMXList | null | eta, partEta, omega | Effect Size |
| `modelTest` | Bool | false |  | Overall model test |
| `modelTerms` | Terms | null |  | Model Terms |
| `ss` | List | 3 | 1, 2, 3 | Sum of squares |
| `homo` | Bool | false |  | Homogeneity test |
| `norm` | Bool | false |  | Normality test |
| `qq` | Bool | false |  | Q-Q Plot |
| `contrasts` | Array | null |  | Contrasts |
| `postHoc` | Terms | null |  | Post Hoc Tests |
| `postHocCorr` | NMXList | ["tukey"] | none, tukey, scheffe, bonf, holm | Correction |
| `postHocES` | NMXList | [] | d | Effect size |
| `postHocEsCi` | Bool | false |  | Confidence Interval |
| `postHocEsCiWidth` | Number | 95 | 50..99.9 | Confidence level |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmPlotData` | Bool | false |  | Observed scores |
| `emmPlotError` | List | ci | none, ci, se | Error bars |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `residsOV` | Output |  |  | Residuals |

## `mancova`: MANCOVA

Menu: ANOVA > MANCOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `deps` | Variables |  | column: numeric | Dependent Variables |
| `factors` | Variables | null | column: factor | Factors |
| `covs` | Variables | null | column: numeric | Covariates |
| `multivar` | NMXList | ["pillai", "wilks", "hotel", … | pillai, wilks, hotel, roy | Multivariate Statistics |
| `boxM` | Bool | false |  | Box's M test for homogeneity of covariance matrices |
| `shapiro` | Bool | false |  | Shapiro-Wilk test for multivariate normality |
| `qqPlot` | Bool | false |  | Q-Q plot of multivariate normality |

## `anovaNP`: One-Way ANOVA (Non-parametric)

Menu: ANOVA > Non-Parametric > One-Way ANOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `deps` | Variables |  |  | Dependent Variables |
| `group` | Variable |  | column: factor | Grouping Variable |
| `es` | Bool | false |  | ε² |
| `pairs` | Bool | false |  | DSCF pairwise comparisons |
| `pairsDunn` | Bool | false |  | Dunn's pairwise comparisons |

## `anovaRMNP`: Repeated Measures ANOVA (Non-parametric)

Menu: ANOVA > Non-Parametric > Repeated Measures ANOVA

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `measures` | Variables |  | column: numeric | Measures |
| `pairs` | Bool | false |  | Pairwise comparisons (Durbin-Conover) |
| `desc` | Bool | false |  | Descriptives |
| `plots` | Bool | false |  | Descriptive plot |
| `plotType` | List | means | means, medians | Plot Type |

## `corrMatrix`: Correlation Matrix

Menu: Regression > Correlation Matrix

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric/factor | Variables |
| `pearson` | Bool | true |  | Pearson |
| `spearman` | Bool | false |  | Spearman |
| `kendall` | Bool | false |  | Kendall's tau-b |
| `sig` | Bool | true |  | Report significance |
| `flag` | Bool | false |  | Flag significant correlations |
| `n` | Bool | false |  | N |
| `ci` | Bool | false |  | Confidence intervals |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence interval width |
| `plots` | Bool | false |  | Correlation matrix |
| `plotDens` | Bool | false |  | Densities for variables |
| `plotStats` | Bool | false |  | Statistics |
| `hypothesis` | List | corr | corr, pos, neg | Hypothesis |

## `corrPart`: Partial Correlation

Menu: Regression > Partial Correlation

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Variables |
| `controls` | Variables |  | column: numeric | Control variables |
| `pearson` | Bool | true |  | Pearson |
| `spearman` | Bool | false |  | Spearman |
| `kendall` | Bool | false |  | Kendall's tau-b |
| `type` | List | part | part, semi | Correlation type |
| `sig` | Bool | true |  | Report significance |
| `flag` | Bool | false |  | Flag significant correlations |
| `n` | Bool | false |  | N |
| `hypothesis` | List | corr | corr, pos, neg | Hypothesis |

## `linReg`: Linear Regression

Menu: Regression > Linear Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent Variable |
| `covs` | Variables | null | column: numeric | Covariates |
| `factors` | Variables | null | column: factor | Factors |
| `weights` | Variable | null | column: numeric | Weights (optional) |
| `blocks` | Array | [[]] |  | Blocks |
| `refLevels` | Array | null |  | Reference Levels |
| `intercept` | List | refLevel | refLevel, grandMean | Intercept |
| `r` | Bool | true |  | R |
| `r2` | Bool | true |  | R² |
| `r2Adj` | Bool | false |  | Adjusted R² |
| `aic` | Bool | false |  | AIC |
| `bic` | Bool | false |  | BIC |
| `rmse` | Bool | false |  | RMSE |
| `modelTest` | Bool | false |  | F test |
| `anova` | Bool | false |  | ANOVA test |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `stdEst` | Bool | false |  | Standardized estimate |
| `ciStdEst` | Bool | false |  | Confidence interval |
| `ciWidthStdEst` | Number | 95 | 50..99.9 | Confidence level |
| `norm` | Bool | false |  | Normality test |
| `qqPlot` | Bool | false |  | Q-Q plot of residuals |
| `resPlots` | Bool | false |  | Residual plots |
| `durbin` | Bool | false |  | Autocorrelation test |
| `collin` | Bool | false |  | Collinearity statistics |
| `cooks` | Bool | false |  | Cook's distance |
| `mahal` | Bool | false |  | Mahalanobis distance |
| `mahalp` | List | 0.001 | 0.05, 0.01, 0.001 |  |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `ciEmm` | Bool | true |  | Confidence interval |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |
| `predictOV` | Output |  |  | Predicted values |
| `residsOV` | Output |  |  | Residuals |
| `cooksOV` | Output |  |  | Cook's distance |
| `mahalOV` | Output |  |  | Mahalanobis distance |

## `logRegBin`: Binomial Logistic Regression

Menu: Regression > Logistic Regression > 2 Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: factor | Dependent Variable |
| `covs` | Variables | null | column: numeric | Covariates |
| `factors` | Variables | null | column: factor | Factors |
| `blocks` | Array | [[]] |  | Blocks |
| `refLevels` | Array | null |  | Reference Levels |
| `modelTest` | Bool | false |  | Overall model test |
| `dev` | Bool | true |  | Deviance |
| `aic` | Bool | true |  | AIC |
| `bic` | Bool | false |  | BIC |
| `pseudoR2` | NMXList | ["r2mf"] | r2mf, r2cs, r2n, r2t | Pseudo R² |
| `omni` | Bool | false |  | Likelihood ratio tests |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `OR` | Bool | false |  | Odds ratio |
| `ciOR` | Bool | false |  | Confidence interval |
| `ciWidthOR` | Number | 95 | 50..99.9 | Confidence level |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `ciEmm` | Bool | true |  | Confidence interval |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |
| `class` | Bool | false |  | Classification table |
| `acc` | Bool | false |  | Accuracy |
| `spec` | Bool | false |  | Specificity |
| `sens` | Bool | false |  | Sensitivity |
| `auc` | Bool | false |  | AUC |
| `rocPlot` | Bool | false |  | ROC curve |
| `cutOff` | Number | 0.5 | 0..1 | Cut-off value |
| `cutOffPlot` | Bool | false |  | Cut-off plot |
| `collin` | Bool | false |  | Collinearity statistics |
| `boxTidwell` | Bool | false |  | Box-Tidwell test |
| `cooks` | Bool | false |  | Cook's distance |
| `predictOV` | Output |  |  | Predicted values |
| `residsOV` | Output |  |  | Residuals |
| `cooksOV` | Output |  |  | Cook's distance |

## `logRegMulti`: Multinomial Logistic Regression

Menu: Regression > Logistic Regression > N Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: factor | Dependent Variable |
| `covs` | Variables | null | column: numeric | Covariates |
| `factors` | Variables | null | column: factor | Factors |
| `blocks` | Array | [[]] |  | Blocks |
| `refLevels` | Array | null |  | Reference Levels |
| `modelTest` | Bool | false |  | Overall model test |
| `dev` | Bool | true |  | Deviance |
| `aic` | Bool | true |  | AIC |
| `bic` | Bool | false |  | BIC |
| `pseudoR2` | NMXList | ["r2mf"] | r2mf, r2cs, r2n | Pseudo R² |
| `omni` | Bool | false |  | Likelihood ratio tests |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `OR` | Bool | false |  | Odds ratio |
| `ciOR` | Bool | false |  | Confidence interval |
| `ciWidthOR` | Number | 95 | 50..99.9 | Confidence level |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `ciEmm` | Bool | true |  | Confidence interval |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |

## `logRegOrd`: Ordinal Logistic Regression

Menu: Regression > Logistic Regression > Ordinal Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: factor | Dependent Variable |
| `covs` | Variables | null | column: numeric | Covariates |
| `factors` | Variables | null | column: factor | Factors |
| `blocks` | Array | [[]] |  | Blocks |
| `refLevels` | Array | null |  | Reference Levels |
| `modelTest` | Bool | false |  | Overall model test |
| `dev` | Bool | true |  | Deviance |
| `aic` | Bool | true |  | AIC |
| `bic` | Bool | false |  | BIC |
| `pseudoR2` | NMXList | ["r2mf"] | r2mf, r2cs, r2n | Pseudo R² |
| `omni` | Bool | false |  | Likelihood ratio tests |
| `thres` | Bool | false |  | Model thresholds |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `OR` | Bool | false |  | Odds ratio |
| `ciOR` | Bool | false |  | Confidence interval |
| `ciWidthOR` | Number | 95 | 50..99.9 | Confidence level |

## `propTest2`: Proportion Test (2 Outcomes)

Menu: Frequencies > One Sample Proportion Tests > 2 Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: factor | Variables |
| `areCounts` | Bool | false |  | Values are counts |
| `testValue` | Number | 0.5 |  | Test value |
| `hypothesis` | List | notequal | notequal, greater, less | Hypothesis |
| `ci` | Bool | false |  | Confidence intervals |
| `ciWidth` | Number | 95 | 50..99.9 |  |
| `bf` | Bool | false |  | Bayes factor |
| `priorA` | Number | 1 | 0.01.. | beta 'a' parameter |
| `priorB` | Number | 1 | 0.01.. | beta 'b' parameter |
| `ciBayes` | Bool | false |  | Credible intervals |
| `ciBayesWidth` | Number | 95 | 50..99.9 |  |
| `postPlots` | Bool | false |  | Posterior plot |

## `propTestN`: Proportion Test (N Outcomes)

Menu: Frequencies > One Sample Proportion Tests > N Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `var` | Variable |  | column: factor | Variable |
| `counts` | Variable | null | column: numeric | Counts (optional) |
| `expected` | Bool | false |  | Expected counts |
| `ratio` | Array | null |  | Expected Proportions |

## `contTables`: Contingency Tables

Menu: Frequencies > Contingency Tables > Independent Samples

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `rows` | Variable |  | column: factor | Rows |
| `cols` | Variable |  | column: factor | Columns |
| `counts` | Variable | null | column: numeric | Counts (optional) |
| `layers` | Variables | null | column: factor | Layers |
| `chiSq` | Bool | true |  | χ² |
| `chiSqCorr` | Bool | false |  | χ² continuity correction |
| `zProp` | Bool | false |  | z test for difference in 2 proportions |
| `likeRat` | Bool | false |  | Likelihood ratio |
| `fisher` | Bool | false |  | Fisher's exact test |
| `contCoef` | Bool | false |  | Contingency coefficient |
| `phiCra` | Bool | false |  | Phi and Cramer's V |
| `diffProp` | Bool | false |  | Difference in proportions |
| `logOdds` | Bool | false |  | Log odds ratio |
| `odds` | Bool | false |  | Odds ratio |
| `relRisk` | Bool | false |  | Relative risk |
| `ci` | Bool | true |  | Confidence intervals |
| `ciWidth` | Number | 95 | 50..99.9 | Interval |
| `compare` | List | rows | rows, columns | Compare |
| `hypothesis` | List | different | different, oneGreater, twoGreater | Alternative hypothesis |
| `gamma` | Bool | false |  | Gamma |
| `taub` | Bool | false |  | Kendall's tau-b |
| `mh` | Bool | false |  | Mantel-Haenszel |
| `obs` | Bool | true |  | Observed counts |
| `exp` | Bool | false |  | Expected counts |
| `pcRow` | Bool | false |  | Row |
| `pcCol` | Bool | false |  | Column |
| `pcTot` | Bool | false |  | Total |
| `barplot` | Bool | false |  | Bar Plot |
| `yaxis` | List | ycounts | ycounts, ypc | Y-axis |
| `yaxisPc` | List | total_pc | total_pc, column_pc, row_pc |  |
| `xaxis` | List | xrows | xrows, xcols | X-axis |
| `bartype` | List | dodge | dodge, stack | Bar Type |
| `resU` | Bool | false |  | Unstandardized residuals |
| `resP` | Bool | false |  | Pearson residuals |
| `hlresP` | Number | 2 |  | Highlight values above |
| `resS` | Bool | false |  | Standardized residuals (adjusted Pearson) |
| `hlresS` | Number | 2 |  | Highlight values above |
| `resA` | Bool | false |  | Deviance residuals (Poisson GLM) |
| `hlresA` | Number | 2 |  | Highlight values above |

## `contTablesPaired`: Paired Samples Contingency Tables

Menu: Frequencies > Contingency Tables > Paired Samples

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `rows` | Variable |  | column: factor | Rows |
| `cols` | Variable |  | column: factor | Columns |
| `counts` | Variable | null | column: numeric | Counts (optional) |
| `chiSq` | Bool | true |  | χ² |
| `chiSqCorr` | Bool | false |  | χ² continuity correction |
| `exact` | Bool | false |  | Log odds ratio exact |
| `pcRow` | Bool | false |  | Row |
| `pcCol` | Bool | false |  | Column |

## `logLinear`: Log-Linear Regression

Menu: Frequencies > Log-Linear Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `factors` | Variables | null | column: factor | Factors |
| `counts` | Variable | null | column: numeric | Counts (optional) |
| `blocks` | Array | [[]] |  | Blocks |
| `refLevels` | Array | null |  | Reference Levels |
| `modelTest` | Bool | false |  | Overall model test |
| `dev` | Bool | true |  | Deviance |
| `aic` | Bool | true |  | AIC |
| `bic` | Bool | false |  | BIC |
| `pseudoR2` | NMXList | ["r2mf"] | r2mf, r2cs, r2n | Pseudo R² |
| `omni` | Bool | false |  | Likelihood ratio tests |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `RR` | Bool | false |  | Rate ratio |
| `ciRR` | Bool | false |  | Confidence interval |
| `ciWidthRR` | Number | 95 | 50..99.9 | Confidence level |
| `emMeans` | Array | [[]] |  | Marginal Means |
| `ciEmm` | Bool | true |  | Confidence interval |
| `ciWidthEmm` | Number | 95 | 50..99.9 | Confidence level |
| `emmPlots` | Bool | true |  | Marginal means plots |
| `emmTables` | Bool | false |  | Marginal means tables |
| `emmWeights` | Bool | true |  | Equal cell weights |

## `reliability`: Reliability Analysis

Menu: Factor > Scale Analysis > Reliability Analysis

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Items |
| `alphaScale` | Bool | true |  | Cronbach's α |
| `omegaScale` | Bool | false |  | McDonald's ω |
| `meanScale` | Bool | false |  | Mean |
| `sdScale` | Bool | false |  | Standard deviation |
| `corPlot` | Bool | false |  | Correlation Heatmap |
| `alphaItems` | Bool | false |  | Cronbach's α (if item is dropped) |
| `omegaItems` | Bool | false |  | McDonald's ω (if item is dropped) |
| `meanItems` | Bool | false |  | Mean |
| `sdItems` | Bool | false |  | Standard deviation |
| `itemRestCor` | Bool | false |  | Item-rest correlation |
| `revItems` | Variables | null |  | Reverse Scaled Items |
| `meanScoreOV` | Output |  |  | Mean score |
| `sumScoreOV` | Output |  |  | Sum score |

## `pca`: Principal Component Analysis

Menu: Factor > Data Reduction > Principal Component Analysis

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Variables |
| `nFactorMethod` | List | parallel | parallel, eigen, fixed | Number of components |
| `nFactors` | Integer | 1 | 1.. |  |
| `minEigen` | Number | 1 |  | Minimum value |
| `rotation` | List | varimax | none, varimax, quartimax, promax, oblimin, simplimax | Rotation |
| `hideLoadings` | Number | 0.3 |  | Hide loadings below |
| `sortLoadings` | Bool | false |  | Sort loadings by size |
| `screePlot` | Bool | false |  | Scree plot |
| `eigen` | Bool | false |  | Initial eigenvalues |
| `factorCor` | Bool | false |  | Component correlations |
| `factorSummary` | Bool | false |  | Component summary |
| `kmo` | Bool | false |  | KMO measure of sampling adequacy |
| `bartlett` | Bool | false |  | Bartlett's test of sphericity |
| `factorScoresOV` | Output |  |  | Component scores |

## `efa`: Exploratory Factor Analysis

Menu: Factor > Data Reduction > Exploratory Factor Analysis

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Variables |
| `nFactorMethod` | List | parallel | parallel, eigen, fixed | Number of factors |
| `nFactors` | Integer | 1 | 1.. |  |
| `minEigen` | Number | 0 |  | Minimum value |
| `extraction` | List | minres | minres, ml, pa | Extraction |
| `rotation` | List | oblimin | none, varimax, quartimax, promax, oblimin, simplimax | Rotation |
| `hideLoadings` | Number | 0.3 |  | Hide loadings below |
| `sortLoadings` | Bool | false |  | Sort loadings by size |
| `screePlot` | Bool | false |  | Scree plot |
| `eigen` | Bool | false |  | Initial eigenvalues |
| `factorCor` | Bool | false |  | Factor correlations |
| `factorSummary` | Bool | false |  | Factor summary |
| `modelFit` | Bool | false |  | Model fit measures |
| `kmo` | Bool | false |  | KMO measure of sampling adequacy |
| `bartlett` | Bool | false |  | Bartlett's test of sphericity |
| `factorScoresOV` | Output |  |  | Factor scores |
| `factorScoreMethod` | List | Thurstone | Thurstone, Bartlett, tenBerge, Anderson, Harman | Estimation method |

## `cfa`: Confirmatory Factor Analysis

Menu: Factor > Data Reduction > Confirmatory Factor Analysis

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `factors` | Array | [{"label": "Factor 1", "vars"… |  | Factors |
| `resCov` | Pairs |  |  | Residual Covariances |
| `miss` | List | fiml | listwise, fiml | Missing Values Method |
| `constrain` | List | facVar | facVar, facInd | Constraints |
| `estTest` | Bool | true |  | Test statistics |
| `ci` | Bool | false |  | Confidence interval |
| `ciWidth` | Number | 95 | 50..99.9 | Confidence level |
| `stdEst` | Bool | false |  | Standardized estimate |
| `factCovEst` | Bool | true |  | Factor covariances |
| `factInterceptEst` | Bool | false |  | Factor intercepts |
| `resCovEst` | Bool | false |  | Residual covariances |
| `resInterceptEst` | Bool | false |  | Residual intercepts |
| `fitMeasures` | NMXList | ["cfi", "tli", "rmsea"] | cfi, tli, srmr, rmsea, aic, bic | Fit Measures |
| `modelTest` | Bool | true |  | χ² test |
| `pathDiagram` | Bool | false |  | Path diagram |
| `corRes` | Bool | false |  | Residuals observed correlation matrix |
| `hlCorRes` | Number | 0.1 |  | Highlight values above |
| `mi` | Bool | false |  | Modification indices |
| `hlMI` | Number | 3 |  | Highlight values above |

## `empty`: Results

Menu: hidden > Results

| Option | Type | Default | Values | Label |
|---|---|---|---|---|

## `weights`: Weights

Menu: hidden > Weights

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `weights` | Variable |  | column: numeric | Weight Variable |
