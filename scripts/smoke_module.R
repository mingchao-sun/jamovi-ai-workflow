# Run a plan (list of {module, analysis, options}) for one module; write one summary line per analysis. Used by smoke_all.py.
args <- commandArgs(trailingOnly = FALSE)
here <- dirname(sub("^--file=", "", grep("^--file=", args, value = TRUE)[1]))
source(file.path(here, "jmv_lib.R"))
a <- commandArgs(trailingOnly = TRUE); plan <- fromJSON(a[1], simplifyVector = FALSE); data <- jmv_read_data(a[2]); outroot <- a[3]; tmo <- as.numeric(a[4])
res <- lapply(plan, function(p) {
  r <- jmv_run(p$module, p$analysis, p$options, data, file.path(outroot, p$module, p$analysis), tmo, a[2])
  jmv_write(r, file.path(outroot, p$module, p$analysis))
  tabs <- 0; if (identical(r$status, "ok")) { cnt <- function(x) { n <- 0; for (e in x) { if (identical(e$type, "Table") && length(e$rows)) n <- n + 1; if (!is.null(e$items)) n <- n + cnt(e$items) }; n }; tabs <- cnt(r$results) }
  list(module = p$module, analysis = p$analysis, status = r$status, error_class = r$error_class, error = r$error, elapsed = r$elapsed_sec, tables_with_rows = tabs, n_warnings = length(r$warnings))
})
write(toJSON(res, auto_unbox = TRUE, null = "null", pretty = TRUE), file.path(outroot, paste0("_summary_", plan[[1]]$module, ".json")))
