# hetfamily 1.0.0

Heterogeneous Treatment Effects Family  (user, 4 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `hetgeneric` | Heterogeneous Effects (BLP, GATES, CLAN) |
| `hetprofile` | Effect Profile (CATE regression) |
| `hetrate` | Priority Curve (RATE) |
| `hetpolicy` | Treatment Rule Value |

## `hetgeneric`: Heterogeneous Effects (BLP, GATES, CLAN)

Menu: Heterogeneity > Heterogeneous Effects

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `prop` | Variable |  | column: numeric | Known propensity score (optional) |
| `lrnLasso` | Bool | true |  | Lasso |
| `lrnRidge` | Bool | false |  | Ridge |
| `lrnEnet` | Bool | false |  | Elastic net |
| `lrnRf` | Bool | false |  | Random forest |
| `lrnOls` | Bool | false |  | Linear regression |
| `groups` | Integer | 5 | 2..10 | Number of groups (GATES, CLAN) |
| `nsplit` | Integer | 50 | 5..500 | Number of sample splits |
| `shareMain` | Number | 0.5 | 0.2..0.8 | Share of the sample used for estimation |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `vcov` | List | hc3 | hc3, hc1, const | Standard errors |
| `lambdaRule` | List | min | min, 1se | Lasso and ridge penalty |
| `monotonize` | Bool | true |  | Sort the group effects (monotonize) |
| `clan` | Bool | true |  | Classification analysis |
| `plot` | Bool | true |  | Group effects plot |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `hetprofile`: Effect Profile (CATE regression)

Menu: Heterogeneity > Effect Profile

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `moderators` | Variables |  | column: numeric/factor | Moderators (default: all covariates) |
| `prop` | Variable |  | column: numeric | Known propensity score (optional) |
| `lrnLasso` | Bool | true |  | Lasso |
| `lrnRidge` | Bool | false |  | Ridge |
| `lrnEnet` | Bool | false |  | Elastic net |
| `lrnRf` | Bool | false |  | Random forest |
| `lrnOls` | Bool | false |  | Linear regression |
| `nsplit` | Integer | 50 | 5..500 | Number of sample splits |
| `shareMain` | Number | 0.5 | 0.2..0.8 | Share of the sample used for estimation |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `vcov` | List | hc3 | hc3, hc1, const | Standard errors |
| `lambdaRule` | List | min | min, 1se | Lasso and ridge penalty |
| `plot` | Bool | true |  | Coefficient plot |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `hetrate`: Priority Curve (RATE)

Menu: Heterogeneity > Priority Curve

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `prop` | Variable |  | column: numeric | Known propensity score (optional) |
| `lrnLasso` | Bool | true |  | Lasso |
| `lrnRidge` | Bool | false |  | Ridge |
| `lrnEnet` | Bool | false |  | Elastic net |
| `lrnRf` | Bool | false |  | Random forest |
| `lrnOls` | Bool | false |  | Linear regression |
| `nsplit` | Integer | 50 | 5..500 | Number of sample splits |
| `nboot` | Integer | 100 | 20..2000 | Bootstrap samples per split |
| `shareMain` | Number | 0.5 | 0.2..0.8 | Share of the sample used for estimation |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `lambdaRule` | List | min | min, 1se | Lasso and ridge penalty |
| `plot` | Bool | true |  | Priority curve plot |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `hetpolicy`: Treatment Rule Value

Menu: Heterogeneity > Treatment Rule

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `covs` | Variables |  | column: numeric/factor | Covariates |
| `prop` | Variable |  | column: numeric | Known propensity score (optional) |
| `lrnLasso` | Bool | true |  | Lasso |
| `lrnRidge` | Bool | false |  | Ridge |
| `lrnEnet` | Bool | false |  | Elastic net |
| `lrnRf` | Bool | false |  | Random forest |
| `lrnOls` | Bool | false |  | Linear regression |
| `cost` | Number | 0 |  | Cost of treating a unit (outcome units) |
| `nsplit` | Integer | 50 | 5..500 | Number of sample splits |
| `shareMain` | Number | 0.5 | 0.2..0.8 | Share of the sample used for estimation |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `lambdaRule` | List | min | min, 1se | Lasso and ridge penalty |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
