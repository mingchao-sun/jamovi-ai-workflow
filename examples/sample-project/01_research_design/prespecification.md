# Pre-specification: Scholarship and later earnings (sample)

Fill this in and get it confirmed BEFORE running the main analysis. Anything you change later goes in the
"Deviations" section with the date and the reason. Every run is logged in `05_analysis_output/logs/run_log.md`
whether or not it is used in the paper.

## 1. Research question
(One sentence. What is the effect of X on Y, for whom, where, when?)

## 2. Identification design
(Randomised experiment / RD / DiD / IV / synthetic control / matching or weighting / selection on observables / descriptive only.
State the source of variation and why it is as good as random.)

## 3. Variables
| Role | Column | Notes |
|---|---|---|
| Outcome | | |
| Treatment / running variable / instrument | | |
| Unit and time identifiers | | |
| Covariates (pre-treatment only) | | |

## 4. Main specification
(Module, analysis, options. This is the one result the paper stands on.)

## 5. Required diagnostics and stop rules
(From the method's file in references/assumptions/. For each: the test, the threshold, and what you do if it fails.)

## 6. Planned robustness checks
(Listed now. Anything not listed here is reported as exploratory.)

## 7. Deviations
(Date, what changed, why.)
