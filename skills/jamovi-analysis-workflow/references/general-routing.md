# General routing: variable types to analyses (jmv)

Module `jmv` unless stated. Confirm exact option names with `describe_analysis`.

## Describe first

| Goal | Analysis |
|---|---|
| Summaries, distributions, missing counts, quick plots | `descriptives` |
| Frequency of categories | `descriptives` with frequency tables, or `contTables` for two variables |
| Bar, box, histogram, scatter, line, Pareto plots | module `scatr`: `jmvbar`, `jmvbox`, `jmvhist`, `scat`, `jmvline`, `pareto` |

## Compare groups (outcome numeric)

| Design | Analysis | Check before trusting it |
|---|---|---|
| Two independent groups | `ttestIS` (Welch, Mann-Whitney options) | normality per group (Shapiro option), equal variance (Levene option); prefer Welch |
| Two measurements on the same units | `ttestPS` | normality of the differences |
| One group against a value | `ttestOneS` | normality |
| 3+ independent groups, one factor | `anovaOneW` (Welch, Games-Howell post hoc), or `anovaNP` if non-normal | variance homogeneity, group sizes |
| Several factors | `anova` | Q-Q plot, Levene; interaction first, then main effects |
| Factor plus numeric covariate | `ancova` | slopes parallel (test the interaction), covariate not affected by the factor |
| Several numeric outcomes | `mancova` | multivariate normality, Box's M |
| Repeated measures | `anovaRM`, `anovaRMNP` | sphericity (use corrections), no missing cells |

Report effect sizes (the effect-size options of each analysis), not only p-values. With many post hoc comparisons name the correction used.

## Relationships

| Variables | Analysis |
|---|---|
| Two or more numeric | `corrMatrix` (Pearson, Spearman, Kendall) |
| Controlling for others | `corrPart` |
| Numeric outcome, predictors | `linReg` (use the diagnostic options: residual plots, Cook's distance, VIF, Durbin-Watson) |
| Binary outcome | `logRegBin` |
| Nominal outcome, 3+ levels | `logRegMulti` |
| Ordinal outcome | `logRegOrd` |
| Counts of categories | `logLinear` |

## Categorical data

| Question | Analysis |
|---|---|
| Two categorical variables | `contTables` (chi-squared; Fisher's exact when expected counts < 5) |
| Matched categorical pairs | `contTablesPaired` (McNemar) |
| One variable against expected proportions | `propTestN`, `propTest2` |

## Scales and structure

| Question | Analysis |
|---|---|
| Internal consistency | `reliability` (alpha, omega; check reverse-keyed items first) |
| Explore number of factors | `efa` (parallel analysis / scree), `pca` for data reduction |
| Test a measurement model | `cfa` (report CFI, TLI, RMSEA, SRMR; look at modification indices only as exploration) |

## Beyond jmv

Search with `list_analyses(query=...)`. Installed community modules often cover mixed models (`gamlj`), path models (`pathj`), effect sizes with CIs (`esci`), power (`jpower`), survey weights (`surveymv`), more plots (`jjstatsplot`, `vijPlots`, `flexplot`). Use `describe_analysis`; if the module is not documented here, say that you are working from the option list alone.

## Always

- State the data used (rows after missing-value handling), the test, and the assumption checks and their outcomes.
- If an assumption check fails, run the robust or non-parametric alternative and report both.
- For anything causal, switch to causal mode: a regression coefficient is not a causal effect without a design.
