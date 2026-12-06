# Run 1: rdfamily::rddens

Purpose: diagnostic: density / manipulation test

### Density discontinuity test  [test]
| H0 | T statistic | p |
|---|---|---|
| Density continuous at the cutoff | 1.4064 | 0.1596 |

_Note: Variance estimator: jackknife. A small p-value is evidence of sorting or manipulation around the cutoff._

### Sample and bandwidths  [sample]
| side | Observations | Effective observations | Bandwidth |
|---|---|---|---|
| Left of cutoff | 1492 | 540 | 0.3471 |
| Right of cutoff | 1508 | 622 | 0.4223 |

Plot [densPlot]: <project>\05_analysis_output\runs\run_001_rdfamily_rddens\rddens_01.png

## How to repeat this in jamovi

1. Open `data.csv` in jamovi (File > Open). On the Data tab, check that numeric columns are Continuous/Ordinal and category columns are Nominal.
2. On the **Analyses** tab, open **RDD** and choose **Validity > Density Test**. (The module 'Regression Discontinuity Family' must be installed: Modules > jamovi library.)
3. Move **x** into the box **Running variable**.
4. The results appear on the right. Compare the tables with the ones above: values should agree except for the last decimals (display rounding).
5. Option names in jamovi can be worded a little differently from the labels used here, and some are inside collapsed sections (click the section title to open it).

## The same analysis in R

```r
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rddens(
  data = data,
  running = "x",
  cutoff = 0
)
result
```

Versions: rdfamily 1.0.0, R 4.6.0.
