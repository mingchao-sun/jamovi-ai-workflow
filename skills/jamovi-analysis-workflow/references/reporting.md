# Reporting rules

## Every report states

1. Question, design and why it identifies the effect (one paragraph).
2. Data: source, unit, N, periods, missing-value handling, sample used by the analysis.
3. Diagnostics and their outcomes, **before** the main estimate. Failed ones in plain words.
4. Main specification as pre-specified, with estimate, interval, estimand and for whom it holds.
5. Robustness checks, all of them, including the ones that disagree.
6. Deviations from the pre-specification, if any.
7. Limits: untestable assumptions, small clusters, external validity.
8. Appendix: the run log (module, analysis, options, version, time, status) from `05_analysis_output/logs/run_log.md`.

## Causal language

| Situation | Allowed | Not allowed |
|---|---|---|
| All required diagnostics pass | "is associated with a change of ... under the assumption that ...", "the estimated effect of ... is ..., under [design] assumptions" | "proves", "demonstrates that X causes" |
| A diagnostic failed or was not run | "the estimate is not credibly causal because ..." ; descriptive wording | "effect", "impact", "caused" without qualification |
| Selection on observables | "estimated effect, assuming no unmeasured confounding", plus the sensitivity result | "the causal effect" |
| Non-significant result | "the interval is [a, b]; effects larger than ... are unlikely" | "no effect" |

## Numbers

- Quote numbers exactly as the tool returned them; round only for display, consistently.
- Give the interval and the standard-error type (robust, clustered at what level).
- Do not call a result "marginally significant". Do not report a p-value without the estimate.
- When there are many tests, name the correction or say none was applied.

## Language of the report

Use jamovi's language (the `language` field of the run results), not the user's, so that prose, tables and figures match; leave `build_report`'s `language` empty. Technical terms may stay in English with a gloss on first use. Tables from `export_table` (LaTeX booktabs or Markdown); figures are PNGs from the run folders; refer to run ids so every number can be traced.
