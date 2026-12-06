# expfamily 1.0.0

Experiments Family  (user, 9 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `exeffect` | Treatment Effects |
| `exri` | Randomization Inference |
| `exmht` | Multiple Outcomes |
| `expower` | Power and Sample Size |
| `exbalance` | Balance and Attrition |
| `exlee` | Bounds under Attrition |
| `exfact` | Factorial Design |
| `exsub` | Subgroup Effects |
| `exbounds` | Worst-Case Bounds |

## `exeffect`: Treatment Effects

Menu: Experiments > Treatment Effects

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `covs` | Variables |  | column: numeric/factor | Covariates (baseline) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `cluster` | Variable |  | column: numeric/factor/id | Cluster |
| `method` | List | diff | diff, adjust, lin | Estimator |
| `se` | List | auto | auto, classical, hc1, hc2, hc3, cr1, cr2 | Standard errors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exri`: Randomization Inference

Menu: Experiments > Randomization Inference

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `cluster` | Variable |  | column: numeric/factor/id | Cluster |
| `stat` | List | diff | diff, rank, tstat | Test statistic |
| `tau` | Number | 0 |  | Hypothesised constant effect |
| `sims` | Integer | 5000 | 100..500000 | Number of simulated randomizations |
| `exactMax` | Integer | 20000 | 100..2000000 | Enumerate all randomizations up to |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `ci` | Bool | true |  | Confidence interval for a constant effect |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Distribution plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exmht`: Multiple Outcomes

Menu: Experiments > Multiple Outcomes

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcomes` | Variables |  | column: numeric | Outcomes |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `covs` | Variables |  | column: numeric/factor | Covariates (baseline) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `bonf` | Bool | true |  | Bonferroni |
| `sidak` | Bool | false |  | Sidak |
| `holm` | Bool | true |  | Holm |
| `hochberg` | Bool | false |  | Hochberg |
| `bh` | Bool | true |  | Benjamini-Hochberg (false discovery rate) |
| `by` | Bool | false |  | Benjamini-Yekutieli (false discovery rate) |
| `wymin` | Bool | true |  | Westfall-Young step-down (min-p) |
| `wymax` | Bool | false |  | Westfall-Young step-down (max-t) |
| `rw` | Bool | true |  | Romano-Wolf step-down (bootstrap) |
| `nperm` | Integer | 2000 | 100..100000 | Permutations (Westfall-Young) |
| `nboot` | Integer | 1000 | 100..50000 | Bootstrap samples (Romano-Wolf) |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `alpha` | Number | 0.05 | 0.001..0.5 | Significance level for the flags |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `expower`: Power and Sample Size

Menu: Experiments > Power and Sample Size

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `mode` | List | power | power, mde, n | Calculate |
| `design` | List | indiv | indiv, cluster | Design |
| `sd` | Number | 1 | 1e-07.. | Standard deviation of the outcome |
| `effect` | Number | 0.3 |  | Effect to detect (outcome units) |
| `alpha` | Number | 0.05 | 0.0001..0.5 | Significance level |
| `target` | Number | 0.8 | 0.5..0.9999 | Target power |
| `sided` | List | two | two, one | Test |
| `share` | Number | 0.5 | 0.01..0.99 | Share assigned to treatment |
| `ntotal` | Integer | 200 | 6.. | Total number of units (individual design) |
| `r2` | Number | 0 | 0..0.99 | Share of variance explained by covariates (R2) |
| `ncov` | Integer | 0 | 0..200 | Number of covariates |
| `clusters` | Integer | 40 | 6.. | Total number of clusters |
| `msize` | Number | 25 | 1.. | Units per cluster |
| `rho` | Number | 0.05 | 0..0.99 | Intracluster correlation |
| `cv` | Number | 0 | 0..5 | Coefficient of variation of the cluster sizes |
| `dataOutcome` | Variable |  | column: numeric | Outcome (to take the standard deviation and correlation fro… |
| `dataCluster` | Variable |  | column: numeric/factor/id | Cluster (to take the correlation from) |
| `dataCovs` | Variables |  | column: numeric/factor | Covariates (to take R2 from) |
| `useData` | Bool | false |  | Take standard deviation, correlation and R2 from the data |
| `plot` | Bool | true |  | Power curve |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exbalance`: Balance and Attrition

Menu: Experiments > Balance and Attrition

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `covs` | Variables |  | column: numeric/factor | Covariates (baseline) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `outcome` | Variable |  | column: numeric | Outcome (for attrition) |
| `nperm` | Integer | 2000 | 100..100000 | Permutations for the joint test |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `flag` | Number | 0.1 | 0.01..2 | Flag standardised differences above |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exlee`: Bounds under Attrition

Menu: Experiments > Bounds under Attrition

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome (missing = not observed) |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `tight` | Variables |  | column: factor/id | Covariates to tighten the bounds (categorical) |
| `direction` | List | auto | auto, up, down | Effect of the treatment on response |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `nboot` | Integer | 1000 | 100..50000 | Bootstrap samples |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exfact`: Factorial Design

Menu: Experiments > Factorial Design

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `factorA` | Variable |  | column: numeric/factor/id | Factor A (treatment 1) |
| `controlA` | String |  |  | Control level of A (blank = the first) |
| `factorB` | Variable |  | column: numeric/factor/id | Factor B (treatment 2) |
| `controlB` | String |  |  | Control level of B (blank = the first) |
| `covs` | Variables |  | column: numeric/factor | Covariates (baseline) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `cluster` | Variable |  | column: numeric/factor/id | Cluster |
| `se` | List | auto | auto, classical, hc1, hc2, hc3, cr1 | Standard errors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exsub`: Subgroup Effects

Menu: Experiments > Subgroup Effects

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `subgroups` | Variables |  | column: factor/id/numeric | Subgroup variables (categorical) |
| `covs` | Variables |  | column: numeric/factor | Covariates (baseline) |
| `block` | Variable |  | column: numeric/factor/id | Block (randomization strata) |
| `cluster` | Variable |  | column: numeric/factor/id | Cluster |
| `method` | List | diff | diff, adjust | Estimator in each subgroup |
| `se` | List | auto | auto, classical, hc1, hc2, hc3, cr1 | Standard errors |
| `adjust` | List | holm | holm, bonferroni, bh, none | Adjust p-values for the number of subgroups |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Forest plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `exbounds`: Worst-Case Bounds

Menu: Experiments > Worst-Case Bounds

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `outcome` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (arms) |
| `control` | String |  |  | Control group value (blank = the first) |
| `armTreat` | String |  |  | Treatment group value (blank = the second) |
| `mode` | List | random | random, selection | Situation |
| `ymin` | String |  |  | Lowest possible outcome (blank = lowest observed) |
| `ymax` | String |  |  | Highest possible outcome (blank = highest observed) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `nboot` | Integer | 1000 | 100..50000 | Bootstrap samples |
| `seed` | Integer | 1234 | 1..999999 | Random seed |
| `plot` | Bool | true |  | Bounds plot |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
