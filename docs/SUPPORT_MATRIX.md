# Smoke-test support matrix (2026-12-04)

Every analysis of every module installed on the development machine was run once with auto-filled variables on a synthetic dataset (200 rows; numeric y1-y3, x1, x2; factors g2, g3; id, cnt), in an R library path limited to that module plus jmv/base/scatr (as jamovi does). 
`ok` means the analysis ran and its results tree was exported. A failure here mostly means the auto-filled options did not meet that analysis's own requirements (needs a binary treatment, study-label fields, pairs, terms and so on); it does not mean the analysis is unsupported. Each such analysis needs a hand-written test case (phase 6).

Total: **165 of 227** ran with auto-filled options.

| Module | ran | total | analyses that did not run with auto-filled options |
|---|---|---|---|
| MAJOR | 0 | 6 | metaAnalysisCorr, metaDichotomousModel, metaDV, metaMeanDiff, metaProportion, metaAlpha |
| Rj | 2 | 2 |  |
| Statkat | 2 | 3 | single |
| deathwatch | 0 | 1 | surv |
| didfamily | 14 | 14 |  |
| distrACTION | 8 | 8 |  |
| dmlfamily | 4 | 5 | dmlirm |
| endoj | 1 | 1 |  |
| esci | 14 | 16 | jamovimetar, jamovimetaproportion |
| expfamily | 2 | 9 | exeffect, exri, exmht, exbalance, exlee, exsub, exbounds |
| flexplot | 2 | 2 |  |
| gamlj | 4 | 4 |  |
| hetfamily | 0 | 4 | hetgeneric, hetprofile, hetrate, hetpolicy |
| ivfamily | 8 | 9 | ivmte |
| jjstatsplot | 10 | 19 | jwaffle, jjsegmentedtotalbar, jjpiestats, advancedraincloud, jjarcdiagram, linechart, statsplot2, hullplot, jjdotchart |
| jmvarcade | 0 | 2 | hangman, blackjack |
| jmvbaseR | 2 | 6 | ttestIS, ttestPS, ttestOneS, correlation |
| jpower | 4 | 4 |  |
| matchfamily | 0 | 7 | psmodel, balance, wtest, nnmatch, ebal, matchcmp, sensobs |
| moretests | 0 | 7 | ttestIS, ttestPS, ttestOneS, anova, ancova, anovaOneW, linReg |
| pathj | 1 | 1 |  |
| rdfamily | 12 | 12 |  |
| scmfamily | 11 | 11 |  |
| sensfamily | 7 | 9 | tesens, selbounds |
| spatialfamily | 9 | 9 |  |
| surveymv | 1 | 1 |  |
| synthcontrol | 1 | 1 |  |
| vijPlots | 16 | 18 | likertplot, corresp |
| jmv | 25 | 28 | ttestPS, anovaRM, cfa |
| scatr | 5 | 8 | jmvbar, scat, pareto |

## Findings that matter for the design

- Library isolation is required. Modules bundle different versions of the same packages (jjstatsplot needs insight >= 1.5, gamlj ships 0.19.1); mixing module libraries breaks loading. `jmvenv.r_env(module)` gives each module only its own library.
- Some modules have no R wrapper function and export only `<name>Class` and `<name>Options` (synthcontrol, endoj, flexplot, moretests). The runner builds the call from that pair, as jamovi does.
- jmv analysis `anova` is exported as `ANOVA`: look up names case-insensitively. `formula` must not be passed as NULL.
- A result group can contain a child named `items` (jmv `reliability`), which hides the `$items` field; children are read by name. `Output` elements (computed columns) are recorded but not exported.
- rdfamily `rd` fails with the obscure message "invalid 'nrow' value" when a covariate is also the outcome or running variable. Other families say "A variable can sit in one box only". Worth a friendlier check in rdfamily (module owner's task, not part of this project).
- 21 analyses fail with "invalid 'row.names' length" when required variables are left unset (pairs, paired variables). Required-option checking belongs in the MCP layer so the agent gets a clear message first.
