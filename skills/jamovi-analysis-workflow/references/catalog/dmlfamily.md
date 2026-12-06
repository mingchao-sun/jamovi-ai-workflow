# dmlfamily 1.0.0

Double Machine Learning Family  (user, 5 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `dmlplr` | DML: Partially Linear Regression |
| `dmlirm` | DML: Binary Treatment (Interactive Model) |
| `dmlpliv` | DML: Partially Linear IV |
| `dmldid` | DML: Difference-in-Differences (Panel) |
| `dmliivm` | DML: Binary Instrument (Interactive IV Model) |

## `dmlplr`: DML: Partially Linear Regression

Menu: DML > Partially Linear Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric | Treatment (numeric) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `lrn_l` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the outcome, E[Y/X] |
| `lrn_m` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the treatment, E[D/X] |
| `rule` | List | lambda.min | lambda.min, lambda.1se | Penalty chosen by cross-validation at |
| `folds` | Integer | 5 | 2..20 | Number of folds |
| `reps` | Integer | 1 | 1..50 | Number of repetitions of the sample split |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `bench` | Variables |  | column: numeric/factor | Benchmark covariates (also used as covariates) |
| `sens` | Bool | false |  | Sensitivity analysis |
| `cfY` | Number | 0.03 | 0..0.99 | Confounder strength for the outcome (cf_y) |
| `cfD` | Number | 0.03 | 0..0.99 | Confounder strength for the treatment (cf_d) |
| `rho` | Number | 1 | -1..1 | Correlation rho (1 = worst case) |
| `sensNull` | Number | 0 |  | Null value for the robustness values |
| `sensPlot` | Bool | true |  | Contour plot of the bounds |
| `sensLim` | Number | 0.2 | 0.01..0.99 | Largest cf_y and cf_d on the plot axes |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dmlirm`: DML: Binary Treatment (Interactive Model)

Menu: DML > Binary Treatment (Interactive Model)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `target` | List | ate | ate, att | Effect |
| `lrn_g` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the outcome, E[Y/X,D] |
| `lrn_m` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the propensity score, P(D=1/X) |
| `trim` | Number | 0.01 | 0.0001..0.2 | Trim propensity scores at |
| `plot` | Bool | true |  | Propensity score plot |
| `rule` | List | lambda.min | lambda.min, lambda.1se | Penalty chosen by cross-validation at |
| `folds` | Integer | 5 | 2..20 | Number of folds |
| `reps` | Integer | 1 | 1..50 | Number of repetitions of the sample split |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `bench` | Variables |  | column: numeric/factor | Benchmark covariates (also used as covariates) |
| `sens` | Bool | false |  | Sensitivity analysis |
| `cfY` | Number | 0.03 | 0..0.99 | Confounder strength for the outcome (cf_y) |
| `cfD` | Number | 0.03 | 0..0.99 | Confounder strength for the treatment (cf_d) |
| `rho` | Number | 1 | -1..1 | Correlation rho (1 = worst case) |
| `sensNull` | Number | 0 |  | Null value for the robustness values |
| `sensPlot` | Bool | true |  | Contour plot of the bounds |
| `sensLim` | Number | 0.2 | 0.01..0.99 | Largest cf_y and cf_d on the plot axes |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dmlpliv`: DML: Partially Linear IV

Menu: DML > Partially Linear IV

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric | Endogenous treatment (numeric) |
| `instr` | Variable |  | column: numeric | Instrument (numeric) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `lrn_l` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the outcome, E[Y/X] |
| `lrn_r` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the treatment, E[D/X] |
| `lrn_m` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the instrument, E[Z/X] |
| `rule` | List | lambda.min | lambda.min, lambda.1se | Penalty chosen by cross-validation at |
| `folds` | Integer | 5 | 2..20 | Number of folds |
| `reps` | Integer | 1 | 1..50 | Number of repetitions of the sample split |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dmldid`: DML: Difference-in-Differences (Panel)

Menu: DML > Difference-in-Differences (Panel)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome after the treatment |
| `before` | Variable |  | column: numeric | Outcome before the treatment |
| `treat` | Variable |  | column: numeric/factor | Treated group (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates (measured before the treatment) |
| `lrn_g` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the change of the outcome of the controls |
| `lrn_m` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the propensity score, P(treated/X) |
| `trim` | Number | 0.01 | 0.0001..0.2 | Trim propensity scores at |
| `plot` | Bool | true |  | Propensity score plot |
| `rule` | List | lambda.min | lambda.min, lambda.1se | Penalty chosen by cross-validation at |
| `folds` | Integer | 5 | 2..20 | Number of folds |
| `reps` | Integer | 1 | 1..50 | Number of repetitions of the sample split |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dmliivm`: DML: Binary Instrument (Interactive IV Model)

Menu: DML > Binary Instrument (Interactive IV)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (0/1) |
| `instr` | Variable |  | column: numeric/factor | Instrument (0/1) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `lrn_g` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the outcome, E[Y/X,Z] |
| `lrn_m` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the instrument, P(Z=1/X) |
| `lrn_r` | List | lasso | ols, lasso, ridge, enet, rf | Learner for the treatment, P(D=1/X,Z) |
| `trim` | Number | 0.01 | 0.0001..0.2 | Trim instrument propensity scores at |
| `plot` | Bool | true |  | Instrument propensity score plot |
| `rule` | List | lambda.min | lambda.min, lambda.1se | Penalty chosen by cross-validation at |
| `folds` | Integer | 5 | 2..20 | Number of folds |
| `reps` | Integer | 1 | 1..50 | Number of repetitions of the sample split |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
