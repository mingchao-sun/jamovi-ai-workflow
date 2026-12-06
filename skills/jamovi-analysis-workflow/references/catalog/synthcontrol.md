# synthcontrol 1.0.0

Synthetic Control  (user, 1 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `scm` | Synthetic Control |

## `scm`: Synthetic Control

Menu: Causal > Panel > Synthetic Control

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
