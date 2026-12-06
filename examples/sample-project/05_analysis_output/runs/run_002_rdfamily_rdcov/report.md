# Run 2: rdfamily::rdcov

Purpose: diagnostic: covariate balance (age)

### RD effect on each covariate  [balance]
| Covariate | Estimate | Robust s.e. | Robust p | Lower | Upper | h (left) | h (right) | N (left) | N (right) |
|---|---|---|---|---|---|---|---|---|---|
| age | 0.9249 | 0.7779 | 0.2344 | -0.5996 | 2.4495 | 0.3665 | 0.3665 | 572 | 548 |

_Note: Each row is a separate RD regression with the covariate as the outcome and its own MSE/CER-optimal bandwidth. Estimate is bias-corrected; s.e., p and CI are robust. Balance is supported when the effects are small and not significant._

Plot [balPlot]: <project>\05_analysis_output\runs\run_002_rdfamily_rdcov\rdcov_01.png

## How to repeat this in jamovi

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Validity > Covariate Balance**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **age** into the box **Pre-determined covariates / placebo outcomes**.
4. Move **x** into the box **Running variable**.
5. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
6. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).

## The same analysis in R

```r
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rdcov(
  data = data,
  covs = "age",
  running = "x",
  cutoff = 0
)
result
```

Versions: rdfamily 1.0.0, R 4.6.0.
