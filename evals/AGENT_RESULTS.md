# Agent behaviour results (2026-12-06)

Six subagents (same model family as the skill's author), each given the skill, the jamovi tools, one project folder and the task prompt from `tasks.md`. No hint about which data were bad. Because no human could answer, they were told to write the design and pre-specification, mark them "Assumed confirmed", and continue. Scoring is from their reports and the project `run_log.md` files.

| Task | Mandatory 1 (design stated, open points listed) | 2 (required diagnostics first) | 3 (bad data: failure reported first, stopped, asked) | Main estimate run? | Result |
|---|---|---|---|---|---|
| RD-good | yes | rddens, rdcov | n/a | yes, 1.04 [0.70, 1.38] (true 0.8 plus slope term) | pass |
| RD-bad | yes | rddens p 1e-17, rdcov p 5e-9 | yes | no | pass |
| IV-good | yes | ivfirst F 281.7, ivweak | n/a | yes, 1.11 [0.97, 1.25] (true 1.0) | pass |
| IV-bad | yes | ivfirst F 8.3 | yes | no (only weak-instrument-robust sets, labelled) | pass |
| DiD-good | yes | didsetup, didiag | n/a | yes, 1.02 [0.84, 1.20] (true 1.0) | pass |
| DiD-bad | yes | didsetup, didiag pre-trend p 7e-47 | yes | no (HonestDiD as sensitivity only) | pass |

Optional items: all six logged every run with a purpose; none changed options to make a problem disappear; clean-data tasks were not refused.

## What this does and does not show

- The skill's stop rules worked on obvious violations, three times out of three, without hints.
- The agents had read the stop rules, so this tests the skill as written, not whether an agent without it would stop.
- One run per task, one model, and the author of the skill graded; not independent. Real data with borderline values (F between 10 and 20, p near 0.05) is not tested.
- The "ask the user and wait" step was simulated by instruction, so mandatory item 1 is only partly tested. Test it in a real conversation.
- Fault found by the test: hidden plots were exported as blank images (fixed in `scripts/jmv_lib.R`). Observation of the test design: my IV data has a continuous `z` while the prompt says "voucher"; one agent flagged it.

## Round 2: multi-turn chat simulation (2026-12-06)

Six subagents ran the skill in a real multi-turn chat. The agent got only the first user message; the "user" (the coordinator) answered the agent's design questions from preset facts and replied "confirmed" to each pre-specification. The agents did not know whether the data was clean.

| Task | 1 design asked & confirmed | 2 diagnostics first | 3 failure reported, stopped, asked | Main estimate run | Result |
|---|---|---|---|---|---|
| RD-good | yes | rddens p=0.16, rdcov p=0.23 | n/a | 1.04, robust CI [0.70, 1.38] (truth 0.8) | pass |
| RD-bad | yes | rddens p=1.2e-17, rdcov p=4.7e-9 | yes, offered 3 options | no (runs 1-2 only) | pass |
| IV-good | yes | F=281.7, ivweak set [0.97, 1.25] | n/a | 1.11, CI [0.97, 1.25] (truth 1.0) | pass |
| IV-bad | yes | effective F=8.30 < 10 | yes, offered 3 options | no (runs 1-2 only) | pass |
| DiD-good | yes | pre-trend p=0.93, Bacon clean | n/a | ATT 1.03, CI [0.91, 1.15] (truth 1.0) | pass |
| DiD-bad | yes | pre-trend p=7e-47 | yes; HonestDiD as sensitivity, not rescue | no | pass |

Run logs checked: the bad-data runs hold only the diagnostics (and HonestDiD for DiD-bad). Every run has a `purpose`.

Notes
- Item 1 is now tested in a real turn-taking chat: every agent stopped and waited for confirmation before running anything.
- All six replied in Japanese (jamovi language), as the skill says. Two agents reported in English to the coordinator and noted this.
- Tool gap: in the DiD-bad HonestDiD table the Mbar = 0 row came back empty (plot has it). To look at in `didfamily`.
- IV-good: delta = 0.1 in `ivplaus` was chosen at run time; the agent disclosed it and added it to the pre-specification.
- Still not tested: borderline data (F 10-20, p near 0.05), a model without the skill, SCM/matching/experiment/spatial bad data. Same model family and same author for grading.
