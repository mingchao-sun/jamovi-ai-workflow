# Effect of a scholarship on later earnings (sample report)

Mingchao Sun, 2026-12-06

## Summary

Sample output of the workflow on synthetic data. Both required diagnostics passed; the estimate applies to students near the cutoff only.

## Methods

Sharp regression discontinuity, cutoff 0 on score x. Diagnostics first (density test, balance of age), then local linear RD with a triangular kernel and MSE-optimal bandwidth.

Data: data.csv (3000 rows). Software: jamovi modules rdfamily 1.0.0; R 4.6.0.

## Results

### 1. rdfamily::rddens (diagnostic: density / manipulation test)  [Run 1]

**Density discontinuity test**

| H0 | T statistic | p |
|---|---|---|
| Density continuous at the cutoff | 1.4064 | 0.1596 |

_Note: Variance estimator: jackknife. A small p-value is evidence of sorting or manipulation around the cutoff._

**Sample and bandwidths**

| side | Observations | Effective observations | Bandwidth |
|---|---|---|---|
| Left of cutoff | 1492 | 540 | 0.3471 |
| Right of cutoff | 1508 | 622 | 0.4223 |

![Estimated density](../05_analysis_output/runs/run_001_rdfamily_rddens/rddens_01.png)

The density test asks whether the number of students is continuous at 0. It is; this gives no sign of manipulation but does not prove there was none.

### 2. rdfamily::rdcov (diagnostic: covariate balance (age))  [Run 2]

**RD effect on each covariate**

| Covariate | Estimate | Robust s.e. | Robust p | Lower | Upper | h (left) | h (right) | N (left) | N (right) |
|---|---|---|---|---|---|---|---|---|---|
| age | 0.9249 | 0.7779 | 0.2344 | -0.5996 | 2.4495 | 0.3665 | 0.3665 | 572 | 548 |

_Note: Each row is a separate RD regression with the covariate as the outcome and its own MSE/CER-optimal bandwidth. Estimate is bias-corrected; s.e., p and CI are robust. Balance is supported when the effects are small and not significant._

![Standardized RD effects on covariates](../05_analysis_output/runs/run_002_rdfamily_rdcov/rdcov_01.png)

Age, measured before the test, shows no jump at 0, so students on both sides look comparable on this variable.

### 3. rdfamily::rd (main specification)  [Run 3]

**Design and sample**

| side | Observations | Effective observations (within h) | Bandwidth h | Bandwidth b (bias) |
|---|---|---|---|---|
| Left of cutoff | 1492 | 519 | 0.336 | 0.5167 |
| Right of cutoff | 1508 | 496 | 0.336 | 0.5167 |

_Note: Cutoff 0; order p = 1, bias order q = 2. Kernel: Triangular. Bandwidth selector: mserd. Variance estimator: nn._

**RD treatment effect**

| Method | Estimate | Std. error | z | p | Lower | Upper |
|---|---|---|---|---|---|---|
| Conventional | 1.0152 | 0.1436 | 7.0717 | 1.531e-12 | 0.7338 | 1.2965 |
| Bias-corrected | 1.0396 | 0.1436 | 7.2416 | 4.433e-13 | 0.7582 | 1.3209 |
| Robust | 1.0396 | 0.1724 | 6.0283 | 1.657e-09 | 0.7016 | 1.3776 |

_Note: Sharp RD. Bias-corrected and Robust use the bias-corrected estimate; Robust adds the variance correction of Calonico et al. (2014). Confidence level 95%._

![RD plot](../05_analysis_output/runs/run_003_rdfamily_rd/rd_01.png)

The main estimate is the jump in y at x = 0 (robust bias-corrected interval in the table). It describes students near the cutoff only.

## Limitations

Synthetic data. One pre-treatment covariate. Validity rests on the stated design assumptions.

## Appendix A. All runs

| Run | Analysis | Status | Purpose | Options |
|---|---|---|---|---|
| 1 | rdfamily::rddens | ok | diagnostic: density / manipulation test | `{"running": "x", "cutoff": 0}` |
| 2 | rdfamily::rdcov | ok | diagnostic: covariate balance (age) | `{"covs": "age", "running": "x", "cutoff": 0}` |
| 3 | rdfamily::rd | ok | main specification | `{"outcome": "y", "running": "x", "cutoff": 0}` |

## Appendix B. How to repeat each analysis in jamovi

**Run 1: rdfamily::rddens**

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Validity > Density Test**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **x** into the box **Running variable**.
4. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
5. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).

**Run 2: rdfamily::rdcov**

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Validity > Covariate Balance**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **age** into the box **Pre-determined covariates / placebo outcomes**.
4. Move **x** into the box **Running variable**.
5. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
6. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).

**Run 3: rdfamily::rd**

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Estimation > Sharp / Fuzzy / Kink RD**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **y** into the box **Outcome**.
4. Move **x** into the box **Running variable**.
5. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
6. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).
