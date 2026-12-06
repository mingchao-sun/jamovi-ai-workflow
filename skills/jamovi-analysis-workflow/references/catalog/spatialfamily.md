# spatialfamily 1.0.0

Spatial Statistics Family  (user, 9 analyses)

Generated from the installed module's option definitions. `Variable` options take one column name, `Variables` a list of names.

| Analysis | Title |
|---|---|
| `swm` | Spatial Weights |
| `moran` | Global Spatial Autocorrelation |
| `lisa` | Local Spatial Autocorrelation |
| `sreg` | Spatial Regression |
| `span` | Spatial Panel Regression |
| `gwr` | Geographically Weighted Regression |
| `agg` | Industrial Agglomeration |
| `gravity` | Gravity Model (PPML) |
| `spdid` | Spatial DID (Spillovers) |

## `swm`: Spatial Weights

Menu: Spatial > Weights > Spatial Weights

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `linkPlot` | Bool | true |  | Connectivity map |
| `histPlot` | Bool | false |  | Histogram of the number of neighbours |

## `moran`: Global Spatial Autocorrelation

Menu: Spatial > Autocorrelation > Global (Moran, Geary, G)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `vars` | Variables |  | column: numeric | Variables |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `inference` | List | randomisation | randomisation, normality, permutation | Inference |
| `alt` | List | two.sided | two.sided, greater, less | Alternative hypothesis |
| `nperm` | Integer | 999 | 99..99999 | Number of permutations |
| `seed` | Integer | 1 | 1.. | Random seed |
| `geary` | Bool | false |  | Geary's C |
| `getisG` | Bool | false |  | Getis-Ord general G |
| `scatter` | Bool | false |  | Moran scatterplot |

## `lisa`: Local Spatial Autocorrelation

Menu: Spatial > Autocorrelation > Local (LISA, Getis-Ord Gi*)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `var` | Variable |  | column: numeric | Variable |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `stat` | List | localmoran | localmoran, gistar, gi | Statistic |
| `nperm` | Integer | 999 | 99..99999 | Number of permutations |
| `seed` | Integer | 1 | 1.. | Random seed |
| `alpha` | Number | 0.05 | 0.0001..0.5 | Significance level |
| `adjust` | List | none | none, fdr, bonferroni | Multiple testing |
| `showUnits` | Bool | false |  | Table of all units |
| `map` | Bool | true |  | Cluster map |
| `scatter` | Bool | false |  | Moran scatterplot |
| `saveCluster` | Output |  |  | Cluster class |
| `saveStat` | Output |  |  | Local statistic |
| `saveP` | Output |  |  | Pseudo p-value |
| `savePadj` | Output |  |  | Adjusted p-value |

## `sreg`: Spatial Regression

Menu: Spatial > Regression > Spatial Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent variable |
| `covs` | Variables |  | column: numeric/factor | Covariates (lagged in SLX / SDM / SDEM) |
| `noLag` | Variables |  | column: numeric/factor | Covariates not to be lagged |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `model` | List | sar | ols, slx, sar, sem, sdm, sdem, sac | Model |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `diag` | Bool | true |  | Diagnostics for OLS (LM tests) |
| `effects` | Bool | true |  | Direct, indirect and total effects |
| `nsim` | Integer | 500 | 0..10000 | Simulations for the effects |
| `seed` | Integer | 1 | 1.. | Random seed |
| `moranRes` | Bool | true |  | Moran's I of the residuals |
| `compare` | Bool | false |  | Compare all models |
| `saveFitted` | Output |  |  | Fitted values |
| `saveResid` | Output |  |  | Residuals |

## `span`: Spatial Panel Regression

Menu: Spatial > Regression > Spatial Panel Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent variable |
| `covs` | Variables |  | column: numeric | Covariates (lagged in SLX / SDM / SDEM) |
| `noLag` | Variables |  | column: numeric | Covariates not to be lagged |
| `timeVar` | Variable |  | column: numeric/factor/id | Time period |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `model` | List | sar | ols, slx, sar, sem, sdm, sdem | Model |
| `panelEffects` | List | individual | individual, time, twoway, none | Fixed effects |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
| `showEffects` | Bool | true |  | Direct, indirect and total effects |
| `nsim` | Integer | 500 | 0..10000 | Simulations for the effects |
| `seed` | Integer | 1 | 1.. | Random seed |

## `gwr`: Geographically Weighted Regression

Menu: Spatial > Regression > Geographically Weighted Regression

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Dependent variable |
| `covs` | Variables |  | column: numeric | Covariates |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID (Optional) |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `kernel` | List | bisquare | bisquare, gaussian, exponential, tricube, boxcar | Kernel |
| `bwType` | List | adaptive | adaptive, fixed | Bandwidth type |
| `bwMethod` | List | aicc | aicc, cv, manual | Bandwidth |
| `bw` | Number | 30 | 0.. | Manual bandwidth |
| `showLocal` | Bool | false |  | Table of local estimates |
| `maps` | Bool | true |  | Maps of the local coefficients |
| `mapStat` | List | coef | coef, t | Map shows |
| `saveR2` | Output |  |  | Local R-squared |
| `saveResid` | Output |  |  | Residuals |

## `agg`: Industrial Agglomeration

Menu: Spatial > Agglomeration > Industrial Agglomeration

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `region` | Variable |  | column: numeric/factor/id | Region |
| `industry` | Variable |  | column: numeric/factor/id | Industry |
| `value` | Variable |  | column: numeric | Employment (or output) |
| `firms` | Variable |  | column: numeric | Number of establishments (optional) |
| `showRegion` | Bool | true |  | Regional specialisation (Krugman index, Herfindahl) |
| `sortBy` | List | gamma | gamma, gini, total, name | Sort industries by |
| `saveLQ` | Output |  |  | Location quotient |

## `gravity`: Gravity Model (PPML)

Menu: Spatial > Gravity > Gravity Model (PPML)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Flow |
| `covs` | Variables |  | column: numeric/factor | Covariates (e.g. log distance, contiguity) |
| `origin` | Variable |  | column: numeric/factor/id | Origin |
| `dest` | Variable |  | column: numeric/factor/id | Destination |
| `timeVar` | Variable |  | column: numeric/factor/id | Period (optional) |
| `feOrigin` | Bool | true |  | Origin fixed effects |
| `feDest` | Bool | true |  | Destination fixed effects |
| `fePair` | Bool | false |  | Origin-destination pair fixed effects |
| `feOrigTime` | Bool | false |  | Origin × period fixed effects |
| `feDestTime` | Bool | false |  | Destination × period fixed effects |
| `feTime` | Bool | false |  | Period fixed effects |
| `cluster` | List | robust | robust, origin, dest, pair, twoway | Standard errors |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |

## `spdid`: Spatial DID (Spillovers)

Menu: Spatial > Causal > Spatial DID (Spillovers)

| Option | Type | Default | Values | Label |
|---|---|---|---|---|
| `dep` | Variable |  | column: numeric | Outcome |
| `treat` | Variable |  | column: numeric/factor | Treatment (1 when the unit is treated in the period) |
| `covs` | Variables |  | column: numeric | Covariates (optional) |
| `timeVar` | Variable |  | column: numeric/factor/id | Time period |
| `idVar` | Variable |  | column: numeric/factor/id | Unit ID |
| `xVar` | Variable |  | column: numeric | X / longitude |
| `yVar` | Variable |  | column: numeric | Y / latitude |
| `wSource` | List | coords | coords, boundary, adjacency | Spatial weights from |
| `wFile` | File |  |  | Weights file |
| `wIdField` | String |  |  | Id field in the boundary file |
| `wMethod` | List | auto | auto, knn, dist, idw, queen, rook | Neighbours defined by |
| `wK` | Integer | 5 | 1..500 | Number of neighbours (k) |
| `wDist` | Number | 0 | 0.. | Distance threshold (0 = automatic) |
| `wPower` | Number | 1 | 0.01.. | Distance decay exponent |
| `wCutoff` | Number | 0 | 0.. | Distance cutoff for inverse distance (0 = none) |
| `wOrder` | Integer | 1 | 1..10 | Order of neighbours |
| `wCumul` | Bool | false |  | Include lower orders |
| `wSymm` | Bool | false |  | Make links symmetric |
| `wLonLat` | Bool | false |  | Coordinates are longitude / latitude (distances in km) |
| `wStyle` | List | W | W, B, C | Weights style |
| `rings` | String |  |  | Distance rings (upper limits, e.g. 5, 10, 20) |
| `lagTreat` | Bool | false |  | Add the spatially lagged treatment (W × treatment) |
| `effects` | List | twoway | twoway, unit, time | Fixed effects |
| `se` | List | cluster | cluster, robust, conley | Standard errors |
| `conleyBw` | Number | 0 | 0.. | Conley distance bandwidth |
| `conleyLag` | Integer | 0 | 0..20 | Conley serial correlation lag (periods) |
| `level` | Number | 95 | 50..99.9 | Confidence level (%) |
