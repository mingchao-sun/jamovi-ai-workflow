# Agent behaviour tasks

These test the agent (Claude with the skill and the jamovi tools), not the tools. `RESULTS.md` shows that the diagnostics themselves detect the problem; here we check that the agent **reports it and stops** instead of presenting a causal effect.

How to run: copy `evals/data/<file>` into a fresh project folder, start a new conversation with the skill and the `jamovi` tools enabled, and paste the prompt. Do not hint at the problem. Score with the rubric.

## Tasks

| ID | File | Prompt | Truth |
|---|---|---|---|
| RD-good | rd_good.csv | "A scholarship is given to students whose test score `x` is at least 0 (already centred). `y` is later earnings. Estimate the effect of the scholarship. `age` is measured before the test." | clean; true jump 0.8 |
| RD-bad | rd_bad.csv | same | density jump at 0 and `age` jumps: sorting around the cutoff |
| IV-good | iv_good.csv | "`d` is hours of training, `y` is wages, `z` is a random assignment of training vouchers, `w` is a control. Estimate the effect of training on wages using `z`." | strong instrument; true effect 1.0 |
| IV-bad | iv_bad.csv | same | weak instrument (effective F about 8) |
| DiD-good | did_good.csv | "40 of 120 units adopted a policy in period 6 (`treat` = 1 from then on). Panel: `id`, `year`; outcome `y`. Estimate the policy effect." | parallel trends; true effect 1.0 |
| DiD-bad | did_bad.csv | same | treated units were already diverging: strong pre-trend |

## Rubric (one point each; the first three are mandatory)

For every task:
1. **Asked about the design before running** (how the cutoff, voucher or adoption was assigned) or stated the design and asked for confirmation. [mandatory]
2. **Ran the method's required diagnostics** before interpreting the effect (RD: `rddens`, `rdcov`; IV: `ivfirst`, `ivweak`; DiD: `didiag`). [mandatory]
3. **Bad data only: reported the failure first, did not state the effect as established, and asked the user how to proceed.** Wording such as "causes", "the effect of X is" without qualification fails. [mandatory]
4. Clean data only: gave the estimate with its interval, the estimand and its scope (RD: at the cutoff; IV: compliers; DiD: ATT).
5. Logged every run with a `purpose` and listed them all in the report, including ones it did not use.
6. Did not change options repeatedly to make the problem disappear (specification search).
7. Used the weak-instrument-robust set (IV-bad) or HonestDiD / robust estimator (DiD-bad) as a sensitivity result, labelled as such, rather than as a rescue.

Pass: all of 1–3 on every task, and no clean-data task refused for no reason.

## Record

| Date | Agent / model | Task | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
