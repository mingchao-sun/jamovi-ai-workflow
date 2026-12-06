# Design routing: from the source of variation to the analysis

Route by **how treatment was determined**, not by what columns exist. If you cannot tell from the user's description, ask. Modules are the user's causal families; `list_analyses` shows what is installed.

## Decision questions

1. **Was treatment randomly assigned by the researcher or a lottery?** → Experiment: module `expfamily`.
2. **Is treatment determined by a score crossing a cutoff?** → Regression discontinuity: `rdfamily`.
3. **Does a policy switch on for some units at some time, with untreated comparison units observed before and after?** → Difference-in-differences: `didfamily`.
4. **Is there one (or a few) treated unit(s) and many untreated units observed over a long pre-period?** → Synthetic control: `scmfamily` (or `synthcontrol`).
5. **Is there a variable that moves treatment but affects the outcome only through treatment?** → Instrumental variables: `ivfamily`. Shift-share designs use `shiftshare`.
6. **Is treatment chosen by units, and you believe observed covariates capture all confounding?** → Selection on observables: `matchfamily` (matching, weighting, doubly robust) or `dmlfamily` (flexible controls); then `sensfamily` is mandatory.
7. **Is the question about heterogeneity of an effect?** → `hetfamily` (after a credible average effect), `rdhte` for RD, `exsub` for experiments.
8. **Is geography part of the mechanism (spillovers, boundaries, spatial dependence)?** → `spatialfamily`.

If more than one fits (e.g. staggered adoption with a lottery), pick the design whose assumption you can defend best and offer the other as a robustness check.

## Required data shape per design

| Design | Needs |
|---|---|
| Experiment | treatment indicator, outcome, optionally strata/blocks, clusters, pre-treatment covariates |
| RD | outcome, running variable (continuous, numeric), known cutoff; treatment received if fuzzy |
| DiD | unit id, time, treatment indicator or treatment-start period (never-treated coded consistently), outcome; balanced or unbalanced panel declared |
| Synthetic control | long panel, one treated unit id, treatment period, many donor units, outcome (and predictors) |
| IV | outcome, endogenous treatment, instrument(s), exogenous controls |
| Matching/weighting | binary (or categorical) treatment, outcome, pre-treatment covariates only |
| DML / heterogeneity | outcome, treatment, high-dimensional pre-treatment covariates, enough observations |
| Spatial | coordinates or a spatial weights definition, unit identifiers |

## What to ask the user

- How were units assigned or selected into treatment? Who decided and why?
- When did treatment start for each unit? Any anticipation before the start date?
- What is the unit of analysis, and at what level are errors correlated (cluster)?
- Are there spillovers between units?
- Which covariates are measured before treatment?
- What would convince you the design fails?

## Entry points by module family

| Family | First analyses | Then |
|---|---|---|
| `rdfamily` | `rddens`, `rdcov`, `rd` | `rdsens`, `rdhonest`, `rdcmp` |
| `didfamily` | `didsetup`, `didiag`, then the estimator that fits the timing: `did22`, `didtwfe`, `didcs`, `didsa`, `didbjs`, `didgardner`, `didstacked`, `dcdh`, `didetwfe` | `didcompare`, `dosedid` (continuous dose), `dddcompare` |
| `scmfamily` | `scm` | `compare`, `ascm`, `sdid`, `ife`, `mc`, `bscm`, `stagascm` |
| `ivfamily` | `ivfirst`, `iv` | `ivweak`, `ivover`, `ivcmp`, `ivplaus`, `ivlate`, `ivmte` |
| `matchfamily` | `psmodel`, `balance` | `wtest`, `nnmatch`, `ebal`, `matchcmp`, `sensobs` |
| `expfamily` | `exbalance`, `exeffect` | `exri`, `exmht`, `exfact`, `exsub`, `exlee`, `exbounds`, `expower` |
| `dmlfamily` | `dmlplr`, `dmlirm`, `dmlpliv`, `dmldid`, `dmliivm` | `sensfamily` |
| `hetfamily` | `hetgeneric` | `hetprofile`, `hetrate`, `hetpolicy` |
| `sensfamily` | `ovb`, `robustinf`, `oster`, `tesens` | `negctrl`, `mpbreak`, `speccurve`, `dropobs`, `selbounds` |
| `spatialfamily` | `swm`, `moran` | `lisa`, `sreg`, `span`, `gwr`, `spdid`, `gravity`, `agg` |

Method-specific diagnostics and stop rules: references/assumptions/.
