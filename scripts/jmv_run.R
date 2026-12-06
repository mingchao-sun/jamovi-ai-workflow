# Headless runner for jamovi analyses (jmv, installed modules, user modules).
# Usage: Rscript jmv_run.R --module rdfamily --analysis rd --options options.json --data data.csv --out outdir [--timeout 600]
# Exit code 0 = ok; 1 = analysis failed (results.json still written, with status/error/error_class); 2 = usage error.
args <- commandArgs(trailingOnly = FALSE)
here <- dirname(sub("^--file=", "", grep("^--file=", args, value = TRUE)[1]))
source(file.path(here, "jmv_lib.R"))
args <- commandArgs(trailingOnly = TRUE)
get <- function(k, default = NULL) { i <- match(paste0("--", k), args); if (is.na(i)) default else args[i + 1] }
module <- get("module"); analysis <- get("analysis"); optfile <- get("options"); datafile <- get("data"); outdir <- get("out", "jmv_out")
if (any(vapply(list(module, analysis, optfile, datafile), is.null, logical(1)))) { message("need --module --analysis --options --data"); quit(status = 2) }
opts <- fromJSON(optfile, simplifyVector = TRUE)
res <- jmv_run(module, analysis, opts, jmv_read_data(datafile), outdir, as.numeric(get("timeout", "600")), datafile)
f <- jmv_write(res, outdir)
cat(res$status, ":", f, if (!is.null(res$error)) paste0("\n", res$error_class, ": ", res$error), "\n")
quit(status = if (res$status == "ok") 0 else 1)
