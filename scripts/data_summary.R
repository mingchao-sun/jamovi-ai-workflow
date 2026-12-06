# Summarise a data file the way the runner will read it. Usage: Rscript data_summary.R data.csv out.json [max_head_rows]
args <- commandArgs(trailingOnly = FALSE)
here <- dirname(sub("^--file=", "", grep("^--file=", args, value = TRUE)[1]))
source(file.path(here, "jmv_lib.R"))
a <- commandArgs(trailingOnly = TRUE)
d <- jmv_read_data(a[1]); nh <- if (length(a) >= 3) as.integer(a[3]) else 5L
cols <- lapply(names(d), function(n) {
  x <- d[[n]]
  base <- list(name = n, type = if (is.factor(x)) "factor" else if (is.numeric(x)) "numeric" else class(x)[1], missing = sum(is.na(x)), unique = length(unique(x[!is.na(x)])))
  if (is.numeric(x) && any(!is.na(x))) base <- c(base, list(min = min(x, na.rm = TRUE), max = max(x, na.rm = TRUE), mean = mean(x, na.rm = TRUE), sd = if (sum(!is.na(x)) > 1) sd(x, na.rm = TRUE) else NA))
  if (is.factor(x)) { lv <- levels(x); base$levels <- head(lv, 20); base$n_levels <- length(lv) }
  base
})
head_rows <- unname(lapply(seq_len(min(nh, nrow(d))), function(i) lapply(as.list(d[i, , drop = FALSE]), function(v) if (is.factor(v)) as.character(v) else v)))
write(toJSON(list(rows = nrow(d), cols = ncol(d), columns = cols, head = head_rows), auto_unbox = TRUE, null = "null", na = "null", digits = NA), a[2])
