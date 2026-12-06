# Environment

- jamovi ships its own R (Windows: `Frameworks/R/bin/Rscript.exe` inside the jamovi folder). The runner uses it with `R_LIBS_USER` unset and `R_LIBS` set to the module's own library plus `jmv`, `base`, `scatr`. A system R is not used.
- Modules live in `%APPDATA%/jamovi/modules/<name>`; built-in ones in the jamovi install folder. Each module is run with only its own packages, because bundled package versions can conflict.
- Run versions: the runner records the R version and the module's R package version (`packageVersion`) in `results.json`; this is what the run log shows. The version in the catalog is the jamovi build version for built-in modules.
- Error classes in `results.json`: `bad_options`, `analysis_error`, `missing_dependency`, `timeout`, `extraction_error`.
  - `missing_dependency`: a package is not installed in jamovi's R for that module. Tell the user; do not try to install packages.
  - `analysis_error`: usually data does not meet the analysis requirements (binary treatment needed, factor expected, too few rows). Read the message; fix input mistakes only.
  - `timeout`: raise it only with the user's agreement.
- Data files: `.csv` (text columns become nominal factors; numeric codes stay numeric) or `.omv`. If a nominal variable is stored as numbers, say so; some analyses need factors.
- Not supported: analyses that need the jamovi interface or write computed variables back into the data set; output of such analyses is noted but not exported. Some analyses also need specific data (a binary treatment, a study label column); the error message says which.
- Privacy: all processing is local. Nothing is uploaded.
