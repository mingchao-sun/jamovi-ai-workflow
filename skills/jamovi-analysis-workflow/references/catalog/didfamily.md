# didfamily 1.0.0

Difference-in-Differences Family  (user, 14 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `didsetup` | Panel Structure Check |
| `did22` | Classic DiD (2x2) |
| `didtwfe` | Two-Way Fixed Effects (TWFE) |
| `didcs` | Callaway & Sant'Anna |
| `didsa` | Sun & Abraham |
| `didbjs` | Borusyak, Jaravel & Spiess (Imputation) |
| `didgardner` | Gardner Two-Stage (did2s) |
| `didstacked` | Stacked DiD |
| `didcompare` | Compare DiD Estimators |
| `didiag` | Bacon, Pre-trend and HonestDiD |
| `dosedid` | Continuous Treatment DiD |
| `dddcompare` | Triple Differences (DDD) |
| `dcdh` | Dynamic DiD for Treatments that Switch |
| `didetwfe` | Extended TWFE (Wooldridge) |

## `didsetup`: Panel Structure Check

Menu: DiD > Panel Structure Check

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable | null | column: numeric | Outcome (optional) |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `plotPalette` | List | color | color, gray | Plot colors |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `did22`: Classic DiD (2x2)

Menu: DiD > Classic DiD (2x2)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `group` | Variable |  | column: numeric/factor/id | Treated group (0/1) |
| `period` | Variable |  | column: numeric/factor/id | Period (two values) |
| `id` | Variable | null | column: numeric/factor/id | Unit ID (optional, panel data) |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `ols` | Bool | true |  | Regression DiD (OLS) |
| `dr` | Bool | true |  | Doubly robust (improved) |
| `drtrad` | Bool | false |  | Doubly robust (traditional) |
| `ipw` | Bool | true |  | Inverse probability weighting |
| `or` | Bool | true |  | Outcome regression |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `didtwfe`: Two-Way Fixed Effects (TWFE)

Menu: DiD > Estimators > Two-Way Fixed Effects (TWFE)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didcs`: Callaway & Sant'Anna

Menu: DiD > Estimators > Callaway & Sant'Anna

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `csControl` | List | nevertreated | nevertreated, notyettreated | Control group |
| `csMethod` | List | dr | dr, ipw, reg | Estimation method (with covariates) |
| `bootstrap` | Bool | false |  | Multiplier bootstrap standard errors |
| `bootReps` | Integer | 999 | 99..9999 | Bootstrap draws |
| `seed` | Integer | 1234 | 1..2147483647 | Random seed |
| `showGT` | Bool | false |  | Group-time effects (heat map) |
| `aggGroup` | Bool | false |  | Effects by cohort |
| `aggCalendar` | Bool | false |  | Effects by calendar time |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didsa`: Sun & Abraham

Menu: DiD > Estimators > Sun & Abraham

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didbjs`: Borusyak, Jaravel & Spiess (Imputation)

Menu: DiD > Estimators > Borusyak, Jaravel & Spiess (Imputation)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didgardner`: Gardner Two-Stage (did2s)

Menu: DiD > Estimators > Gardner Two-Stage (did2s)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didstacked`: Stacked DiD

Menu: DiD > Estimators > Stacked DiD

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |

## `didcompare`: Compare DiD Estimators

Menu: DiD > Compare > Compare DiD Estimators

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `weights` | Variable | null | column: numeric | Sampling weights (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `twfe` | Bool | true |  | Two-way fixed effects (TWFE) |
| `cs` | Bool | true |  | Callaway & Sant'Anna |
| `sa` | Bool | true |  | Sun & Abraham |
| `bjs` | Bool | true |  | Borusyak, Jaravel & Spiess (imputation) |
| `gardner` | Bool | true |  | Gardner two-stage (did2s) |
| `stacked` | Bool | true |  | Stacked DiD |
| `csControl` | List | nevertreated | nevertreated, notyettreated | Callaway & Sant'Anna control group |
| `csMethod` | List | dr | dr, ipw, reg | Callaway & Sant'Anna estimation method (with covariates) |
| `bootstrap` | Bool | false |  | Callaway & Sant'Anna bootstrap standard errors |
| `bootReps` | Integer | 999 | 99..9999 | Bootstrap draws |
| `seed` | Integer | 1234 | 1..2147483647 | Random seed |
| `showForest` | Bool | true |  | Forest plot of overall ATT |
| `showGT` | Bool | false |  | Callaway & Sant'Anna group-time effects (heat map) |
| `aggGroup` | Bool | false |  | Callaway & Sant'Anna effects by cohort |
| `aggCalendar` | Bool | false |  | Callaway & Sant'Anna effects by calendar time |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |
| `plotDodge` | Number | 0.5 | 0..1 | Spacing between estimators (error bars) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `didiag`: Bacon, Pre-trend and HonestDiD

Menu: DiD > Diagnostics and extensions > Bacon, Pre-trend and HonestDiD

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `bacon` | Bool | true |  | Goodman-Bacon decomposition |
| `weights` | Bool | true |  | TWFE weights on treated observations |
| `pretest` | Bool | true |  | Joint pre-trend tests |
| `honest` | Bool | false |  | HonestDiD sensitivity analysis (slow) |
| `honestBase` | List | cs | cs, sa | Event study to analyse |
| `honestTarget` | List | first | first, average | Effect of interest |
| `honestMbar` | Number | 2 | 0.1..10 | Largest relative magnitude (Mbar) |
| `ptpower` | Bool | false |  | Power of the pre-trend test (Roth 2022) |
| `ptBase` | List | sa | cs, sa | Event study to analyse |
| `ptSlope` | Number | 0 |  | Hypothesized trend (slope per period) |
| `csControl` | List | nevertreated | nevertreated, notyettreated | Callaway & Sant'Anna control group |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dosedid`: Continuous Treatment DiD

Menu: DiD > Diagnostics and extensions > Continuous Treatment DiD

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | First treated period |
| `dose` | Variable |  | column: numeric | Dose (constant within unit, 0 if untreated) |
| `csControl` | List | nevertreated | nevertreated, notyettreated | Control group |
| `degree` | Integer | 1 | 1..5 | Spline degree |
| `knots` | Integer | 0 | 0..8 | Number of interior knots |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dddcompare`: Triple Differences (DDD)

Menu: DiD > Diagnostics and extensions > Triple Differences (DDD)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | First treated period |
| `part` | Variable |  | column: numeric/factor/id | Eligibility (0/1) |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `csControl` | List | nevertreated | nevertreated, notyettreated | Control group |
| `csMethod` | List | dr | dr, ipw, reg | Estimation method |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |
| `plotDodge` | Number | 0.5 | 0..1 | Spacing between estimators (error bars) |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `dcdh`: Dynamic DiD for Treatments that Switch

Menu: DiD > Diagnostics and extensions > Treatment Switching On and Off

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Group ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment (0/1) |
| `effects` | Integer | 3 | 1..15 | Number of effects |
| `placebo` | Integer | 2 | 0..10 | Number of placebos |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plot` | Bool | true |  | Event study plot |
| `plotPalette` | List | color | color, gray | Plot colors |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |

## `didetwfe`: Extended TWFE (Wooldridge)

Menu: DiD > Estimators > Extended TWFE (Wooldridge)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `id` | Variable |  | column: numeric/factor/id | Unit ID |
| `time` | Variable |  | column: numeric | Time period |
| `treat` | Variable |  | column: numeric/factor/id | Treatment variable |
| `covs` | Variables | null | column: numeric/factor | Covariates |
| `cluster` | Variable | null | column: numeric/factor/id | Cluster variable (optional) |
| `treatType` | List | indicator | indicator, cohort | Treatment variable is |
| `etControl` | List | notyettreated | notyettreated, nevertreated | Control group |
| `etFamily` | List | gaussian | gaussian, poisson, logit | Model for the outcome |
| `aggGroup` | Bool | false |  | Effects by cohort |
| `aggCalendar` | Bool | false |  | Effects by calendar time |
| `showHelp` | Bool | false |  | Method notes |
| `showGuide` | Bool | false |  | Data and setup guide |
| `showCode` | Bool | false |  | Show reproducible R code |
| `minE` | Integer | -4 | -50..-1 | Event window, from |
| `maxE` | Integer | 4 | 0..50 | Event window, to |
| `ciLevel` | Number | 95 | 50..99.9 | Confidence level (%) |
| `plotPalette` | List | color | color, gray | Plot colors |
| `plotCI` | List | bars | bars, ribbon | Show confidence intervals as |
