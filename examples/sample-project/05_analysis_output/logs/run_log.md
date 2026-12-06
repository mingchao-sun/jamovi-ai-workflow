# Run log

Every analysis run is recorded here, including failed ones and ones not used in the report.

## run_001: rdfamily.rddens (ok)

- time: 2026-12-06T23:14:34
- module version: 1.0.0; R 4.6.0
- data: <project>\data.csv
- elapsed: 1.18 s
- purpose: diagnostic: density / manipulation test
- options: `{"running": "x", "cutoff": 0}`
- folder: <project>\05_analysis_output\runs\run_001_rdfamily_rddens

## run_002: rdfamily.rdcov (ok)

- time: 2026-12-06T23:14:41
- module version: 1.0.0; R 4.6.0
- data: <project>\data.csv
- elapsed: 0.84 s
- purpose: diagnostic: covariate balance (age)
- options: `{"covs": ["age"], "running": "x", "cutoff": 0}`
- folder: <project>\05_analysis_output\runs\run_002_rdfamily_rdcov

## run_003: rdfamily.rd (ok)

- time: 2026-12-06T23:14:49
- module version: 1.0.0; R 4.6.0
- data: <project>\data.csv
- elapsed: 0.95 s
- purpose: main specification
- options: `{"outcome": "y", "running": "x", "cutoff": 0}`
- folder: <project>\05_analysis_output\runs\run_003_rdfamily_rd

