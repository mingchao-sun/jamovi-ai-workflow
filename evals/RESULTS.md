# Evaluation: do the diagnostics detect broken assumptions?

Run 2026-12-06. Data: `evals/make_data.py` (seeded). This checks the tools and thresholds, not the agent's behaviour (see `tasks.md`).

| Design | Diagnostic | Clean data | Bad data | Rule used in the skill |
|---|---|---|---|---|
| RD | Density (manipulation) test p | 0.1596 ok | 1.209e-17 ok | p < 0.05 means STOP |
| RD | Covariate jump at cutoff, robust p | 0.2344 ok | 4.71e-09 ok | p < 0.05 on a pre-treatment covariate means STOP |
| IV | Montiel Olea-Pflueger effective F | 281.7 ok | 8.299 ok | F < 10 means STOP; F below the 10% bias critical value (23.1) is weak |
| DiD | Joint pre-trend test, TWFE p | 0.9747 ok | 4.941e-23 ok | p < 0.05 means STOP |

Overall: all checks pass
