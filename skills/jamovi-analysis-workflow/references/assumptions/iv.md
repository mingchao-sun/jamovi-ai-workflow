# Instrumental variables (ivfamily)

Identifying assumptions: relevance (instrument moves treatment), exclusion (instrument affects outcome only through treatment), independence (instrument as good as random given controls), monotonicity for LATE. Only relevance is testable.

## Required diagnostics

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| First stage strength | `ivfirst` | robust (effective) first-stage F well above 10 (the rule of thumb; higher is safer), instrument coefficient has the expected sign | Weak instrument: STOP the 2SLS interpretation. Report with `ivweak` (Anderson-Rubin and other weak-instrument-robust confidence sets) only |
| Weak-instrument-robust inference | `ivweak` | robust set is bounded and close to the 2SLS interval | If unbounded or very wide, say the data do not identify the effect |
| Overidentification (only if more instruments than endogenous variables) | `ivover` | Sargan/Hansen not rejected; endogeneity (Durbin-Wu-Hausman) test reported | Rejection means at least one instrument is invalid; it does not say which. Do not drop instruments to get a pass without recording it |
| Exclusion restriction | not testable | write the argument in words; with `ivplaus` show how results change if the instrument has a small direct effect | If the user cannot argue it, STOP |
| Compare with OLS | `ivcmp` | difference is plausible in sign and size given the endogeneity story | Large unexplained gaps deserve a comment |

## Estimands

With heterogeneous effects 2SLS estimates a LATE for compliers, not the ATE. `ivlate` (binary instrument) reports the complier share and compliance types. `ivmte` explores marginal treatment effects (model-based; label as such). Shift-share: `shiftshare` requires an argument about shares or shocks being exogenous; report which.

## Interpretation

Report first-stage F, the 2SLS estimate with robust or clustered errors, and the robust confidence set. Never describe a 2SLS estimate as "the effect of X" without saying which units it applies to.
