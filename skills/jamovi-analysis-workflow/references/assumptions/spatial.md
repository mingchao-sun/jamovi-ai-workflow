# Spatial analysis (spatialfamily)

Spatial methods describe or model dependence. Causal claims still need a design.

## Required checks

| Check | Analysis | Pass | If it fails |
|---|---|---|---|
| Spatial weights are defined and justified | `swm` | contiguity or distance rule matches the mechanism; no isolates (or handled); row-standardisation declared | Compare results under at least one other weights matrix and report |
| Spatial autocorrelation in the outcome and in OLS residuals | `moran`, `lisa` | Moran's I and permutation p-value reported; clusters mapped | If residuals are autocorrelated, use `sreg` or `span` rather than OLS; do not report OLS standard errors alone |
| Choice of spatial model | `sreg` (lag, error, Durbin) | model choice by pre-specified tests and theory | Report the direct, indirect and total effects, not only the coefficient: in lag models the coefficient is not the marginal effect |
| Spatial heterogeneity | `gwr` | bandwidth selection reported | Local coefficients are exploratory; do not map "significant" cells without multiple-testing caution |
| Spillovers in DiD-type designs | `spdid` | spillover ring defined beforehand | Report both direct and spillover effects; comparison units that receive spillovers are contaminated |

`gravity` (PPML) and `agg` (industrial agglomeration indices) are specialised; read the module's own notes and state the assumptions the method requires. Projection and distance units: confirm with the user.
