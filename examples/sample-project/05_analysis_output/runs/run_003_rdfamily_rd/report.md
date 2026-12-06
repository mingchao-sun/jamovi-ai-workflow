# Run 3: rdfamily::rd

Purpose: main specification

### Design and sample  [design]
| side | Observations | Effective observations (within h) | Bandwidth h | Bandwidth b (bias) |
|---|---|---|---|---|
| Left of cutoff | 1492 | 519 | 0.336 | 0.5167 |
| Right of cutoff | 1508 | 496 | 0.336 | 0.5167 |

_Note: Cutoff 0; order p = 1, bias order q = 2. Kernel: Triangular. Bandwidth selector: mserd. Variance estimator: nn._

### RD treatment effect  [estimates]
| Method | Estimate | Std. error | z | p | Lower | Upper |
|---|---|---|---|---|---|---|
| Conventional | 1.0152 | 0.1436 | 7.0717 | 1.531e-12 | 0.7338 | 1.2965 |
| Bias-corrected | 1.0396 | 0.1436 | 7.2416 | 4.433e-13 | 0.7582 | 1.3209 |
| Robust | 1.0396 | 0.1724 | 6.0283 | 1.657e-09 | 0.7016 | 1.3776 |

_Note: Sharp RD. Bias-corrected and Robust use the bias-corrected estimate; Robust adds the variance correction of Calonico et al. (2014). Confidence level 95%._

Plot [rdPlot]: <project>\05_analysis_output\runs\run_003_rdfamily_rd\rd_01.png

## How to repeat this in jamovi

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Estimation > Sharp / Fuzzy / Kink RD**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **y** into the box **Outcome**.
4. Move **x** into the box **Running variable**.
5. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
6. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).

## The same analysis in R

```r
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rd(
  data = data,
  outcome = "y",
  running = "x",
  cutoff = 0
)
result
```

Versions: rdfamily 1.0.0, R 4.6.0.
