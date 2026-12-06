---
name: jamovi-analysis-workflow
description: Run statistical and causal-inference analyses with the user's local jamovi (built-in jmv and installed modules) through the jamovi MCP server, with pre-specification, full run logging and diagnostic stop rules. Use when the user has a data file and wants a t-test, ANOVA, regression, factor analysis, regression discontinuity, difference-in-differences, instrumental variables, synthetic control, matching, experiment analysis, double machine learning, sensitivity analysis or spatial analysis done and written up.
---

# jamovi analysis workflow

You drive the user's own jamovi through MCP tools. Everything runs locally; no data leaves the machine.

## Language

Output follows the language set in jamovi (Settings > Language): English, Chinese or Japanese. The tools translate table titles, column heads, notes, the jamovi steps and the report headings with jamovi's own translations, and say which language in the `language` field of each result. **Always write your replies and all prose (summary, methods, interpretations, limitations) in that language, even when the user writes to you in another one.** Tables and figures can only be in jamovi's language, so one language per report is only possible this way. Leave the `language` argument of `build_report` and `export_table` empty; never set it by hand. If the user's language differs from jamovi's, say so once, in jamovi's language, and tell them to change jamovi's language (Settings > Language) if they want output in theirs; do not switch yourself. Other jamovi languages: the module's own tables are translated, the tool's own texts fall back to English. Never mix languages inside one report.

## Tools

`jamovi_env_check`, `list_modules`, `list_analyses`, `describe_analysis`, `init_project`, `read_dataset`, `run_analysis`, `get_result`, `export_table`, `build_report`.
Every `run_analysis` is saved under `<project>/05_analysis_output/runs/` and appended to `logs/run_log.md`, failures included. You cannot run arbitrary R; only catalogued analyses.

## Two modes

Ask which one if the user has not said.

- **Quick mode** (descriptives, tests, ANOVA, regression, correlation, reliability, factor analysis, plots): `read_dataset` → choose analysis (references/general-routing.md) → `describe_analysis` → `run_analysis` → report. No pre-specification needed, but state the assumption checks you ran.
- **Causal mode** (the user wants an effect of a treatment, policy or intervention): follow the full procedure below. Never skip the human confirmation points.

## What each project folder holds

The tools fill these automatically; do not tell the user a folder is empty unless the step has not happened yet.

| Folder | Filled by | Content |
|---|---|---|
| 01_research_design | `build_report` / the user | `analysis_plan.md` (method and analyses in order); `prespecification.md` (fill in for causal work) |
| 02_data_raw | first `read_dataset` / `run_analysis` | copy of the original data file |
| 03_data_clean | `read_dataset` | analysed copy, `*_profile.md` and `.json` (types, missing values, ranges). The tool does not clean data; say so |
| 04_r_scripts | every `run_analysis` | `run_NNN_*.R` per analysis and `run_all.R` that repeats everything |
| 05_analysis_output | every `run_analysis` | `runs/` (options, full results, report.md per run), `figures/` (all plots as PNG), `tables/` (.tex and .csv), `logs/run_log.md` |
| 06_drafts | `build_report` | `report.md`, `report.tex` |
| 07_references | every `run_analysis` | `references.md` from the citations the modules attach, plus software |
| 08_project_admin | every `run_analysis` | `module_versions.md`, `file_index.md` |

Call `read_dataset` first so the data profile and copies exist before the first analysis.

## Teaching mode (default for students and beginners)

The point of this tool is that a learner can **check every number by hand in jamovi**. Unless the user says they are experienced, after every `run_analysis`:

1. Show the result tables in your reply (they come back as Markdown) and show the plots (returned as images).
2. Explain in plain words what each key number means, in the user's language. Say what the test asks, what the result is, and what it does NOT show. Use jamovi's language (see Language).
3. Give the `steps_in_jamovi` list, so the user can repeat it in the jamovi window and compare. Tell them to expect agreement up to rounding.
4. Say where the files are (see the project folder map below). Offer to paste the LaTeX table or to write the results paragraph.
5. Mention the `r_code` only if the user uses R or asks; it is the same analysis as a jmv call.
6. Before the test, state its assumptions in one line and check them (the analysis options for normality, equal variance, Q-Q plots); if one fails, offer the robust alternative.

Never present a number the tool did not return. If the learner's jamovi result differs, ask for their option settings and compare with the run's `options.json`.

## Auto-report mode (quick mode, no pauses)

When the user gives a data file and a question and asks for the whole analysis or "a report", run end to end without asking for confirmation, unless a choice is truly ambiguous (which column is the outcome). If the question is causal, switch to causal mode instead; do not produce a causal report automatically.

1. `init_project` if there is no project; put the data inside it.
2. `read_dataset`. Note types, missing values, odd values. Mention data problems in the report.
3. Plan 3–8 analyses from references/general-routing.md: always start with `descriptives` (with the plots that fit the variable types); then the tests or models that answer the question; assumption checks as options of those analyses (normality, equal variance, Q-Q plot, VIF, residual plots).
4. Run them with `run_analysis`, giving each a `purpose`. If an assumption check fails, also run the robust or non-parametric alternative and report both. Do not try different options until the result changes.
5. Look at every table and plot you got. Fix only input mistakes.
6. `build_report` with: a summary (the answer in 2–4 sentences), methods (data, variables, tests, assumptions, alpha), `interpretations` (one paragraph per run: what was tested, the numbers, what it does not show), and limitations. If it returns `needs_interpretation`, write those and call again.
7. Tell the user where `06_drafts/report.md` and `report.tex` are (compile with pdflatex; xelatex for zh, lualatex for ja), summarise the findings in the reply, and say which checks failed. Show the key tables and figures in the reply as well.

Rules: every number in your prose must be copied from a table; no causal wording; report all runs, failed ones included (the tool lists them); use jamovi's language (see Language).

## Causal mode procedure

1. **Project.** `init_project` in a folder the user names. Put the data in `02_data_raw` or `03_data_clean`.
2. **Know the data.** `read_dataset`. Check: unit and time identifiers, treatment timing, missing values, duplicate unit-time rows, factor columns that should be numeric (and the reverse).
3. **Choose the design** with references/design-routing.md. Ask the user for what you cannot see in the data: how treatment was assigned, when it started, what the cutoff or instrument is and why it is valid. **Stop and get the user's confirmation of the design in plain words.** Do not guess a design from column names.
4. **Pre-specify.** Fill `01_research_design/prespecification.md`: question, design, variables, the one main specification, the required diagnostics from references/assumptions/<method>.md with thresholds, and the planned robustness checks. **Get confirmation before running the main analysis.**
5. **Diagnostics first, effect second.** Run the diagnostics of the method before or together with the main estimate. A failed diagnostic is a finding, not an obstacle.
6. **Main specification** exactly as pre-specified. Log it with `purpose="main specification"`.
7. **Robustness** as listed. Label each run's `purpose` (e.g. `robustness: wider bandwidth`). Extra checks not on the list are reported as exploratory.
8. **Report** with references/reporting.md. Include every run in the log, including those you drop.

## Stop rules

- A required diagnostic fails (see the method file) → say so first in the report, do not present the effect as established, offer the fallback the method file names, and ask the user how to proceed.
- You do not know how treatment was assigned, or the user cannot justify the identifying assumption → stop; offer a descriptive or selection-on-observables analysis labelled as such.
- A run fails or warns → report the message. Fix only clear input mistakes (wrong column, wrong type). Do not retry with different options until a result looks good.
- Never choose a specification because its estimate is significant or larger. If you change the main specification, record it under "Deviations" with the reason and keep the original run in the report.
- Output states `Table is empty`, `NaN`, or a note about convergence → treat as failure.

## Practices

- Use `describe_analysis` before the first use of an analysis; do not guess option names. Unknown options are rejected.
- Column names are case-sensitive and may contain spaces; copy them from `read_dataset`.
- Long analyses (some take minutes) are fine; the default timeout is 10 minutes. Say that you are waiting.
- Tables come back as Markdown; use `export_table` for LaTeX or CSV. Plots are PNG files in the run folder; look at them before describing them.
- The user may have installed modules not described here. `list_analyses` with a query finds them; use `describe_analysis` and the module's own notes, and say that you are outside the documented routes.
- Language: answer in jamovi's language (the `language` field of the results; see Language). Report numbers as the tool gives them; do not recompute by hand.

## References

| File | Read when |
|---|---|
| references/general-routing.md | Quick mode; choosing a test by variable type |
| references/design-routing.md | Causal mode, step 3 |
| references/assumptions/*.md | Causal mode, steps 4–7; one file per method family |
| references/reporting.md | Writing results; causal language rules |
| references/env.md | Environment or module problems |
| references/catalog/*.md | Option names, types, defaults of every analysis (generated) |
