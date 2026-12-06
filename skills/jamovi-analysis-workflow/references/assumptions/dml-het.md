# Double machine learning and heterogeneous effects (dmlfamily, hetfamily)

DML gives a valid estimate of a low-dimensional effect when many controls are needed, **given** the same identifying assumption as the corresponding design (unconfoundedness, a valid instrument, parallel trends). It does not create identification.

## Required checks

| Check | How | Pass | If it fails |
|---|---|---|---|
| Design assumption stated | ask the user | one of the design files applies | STOP; DML is not a design |
| Overlap (binary treatment, `dmlirm`) | propensity distribution in the output; `matchfamily` `psmodel` | no mass near 0 or 1 | Trim and record |
| Stability across learners and folds | rerun with another learner or seed (pre-specified) | estimates and intervals similar | Report the spread; do not pick the best |
| Cross-fitting folds and repetitions | options of the analysis | at least 5 folds, several repetitions | Report the repetition-median estimate |
| Sensitivity | `sensfamily` (`ovb`, `robustinf`) | conclusion survives plausible confounding | Report |

Estimators: `dmlplr` (partially linear), `dmlirm` (binary treatment), `dmlpliv` (instrument), `dmliivm` (binary instrument), `dmldid` (panel DiD; apply did.md checks too).

## Heterogeneity (hetfamily)

- Run only after a credible average effect exists.
- `hetgeneric`: best linear predictor, GATES, CLAN. Report whether heterogeneity is detected (BLP slope on heterogeneity) before describing who gains.
- `hetprofile`, `hetrate`, `hetpolicy`: exploratory unless the subgroups and rule were pre-specified. Policy-value estimates need held-out data or cross-fitting; say which.
- Do not search over many subgroup definitions and report the best. Every variant is logged.
