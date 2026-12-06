# Core of the headless runner: run one analysis and turn the results tree into a plain list.
suppressMessages({library(jmvcore); library(jsonlite)})

jmv_read_data <- function(path) {
  if (grepl("[.]csv$", path, TRUE)) {
    d <- read.csv(path, check.names = FALSE, stringsAsFactors = FALSE)
    for (n in names(d)) if (is.character(d[[n]])) d[[n]] <- factor(d[[n]])   # jamovi nominal variables are factors
    d
  } else if (grepl("[.]omv$", path, TRUE)) jmvReadWrite::read_omv(path)
  else stop("unsupported data file (use .csv or .omv): ", path)
}

.priv <- function(x, f) tryCatch(x$.__enclos_env__$private[[f]], error = function(e) NULL)

# Children of a Group or Array. Group children are read by name, because a child called "items" (jmv::reliability) shadows the $items field.
jmv_kids <- function(x) {
  if (inherits(x, "Array")) return(tryCatch(x$items, error = function(e) NULL))
  nm <- tryCatch(names(x), error = function(e) NULL)
  if (is.null(nm)) return(NULL)
  setNames(lapply(nm, function(n) x[[n]]), nm)
}

jmv_walk <- function(x, outdir, analysis, counter) {
  cls <- class(x)[1]
  rf <- .priv(x, ".refs"); if (length(rf)) counter$refs <- union(counter$refs, as.character(rf))
  base <- list(name = x$name, type = cls, title = tryCatch(x$title, error = function(e) NULL),
               visible = isTRUE(tryCatch(x$visible, error = function(e) TRUE)))
  if (cls == "Table") {
    df <- tryCatch(x$asDF, error = function(e) NULL)
    base$columns <- if (!is.null(df)) names(df) else list()
    cc <- .priv(x, ".columns")
    ct <- if (length(cc)) lapply(cc, function(z) tryCatch(as.character(z$title)[1], error = function(e) "")) else list()
    base$col_titles <- if (length(ct)) setNames(ct, vapply(cc, function(z) z$name, "")) else list()
    base$rows <- if (!is.null(df)) unname(lapply(seq_len(nrow(df)), function(i) as.list(df[i, , drop = FALSE]))) else list()
    nt <- .priv(x, ".notes"); base$notes <- if (length(nt)) unname(lapply(nt, function(n) n$note)) else list()
  } else if (cls %in% c("Html", "Preformatted", "Notice")) {
    base$content <- tryCatch(x$content, error = function(e) NULL)
  } else if (cls == "Image" && !isTRUE(base$visible)) {
    base$file <- NULL   # hidden plots render as blank placeholders; do not export them
  } else if (cls == "Image") {
    counter$n <- counter$n + 1; f <- file.path(outdir, sprintf("%s_%02d.png", analysis, counter$n))
    ok <- tryCatch({ x$saveAs(f); file.exists(f) }, error = function(e) FALSE)
    base$file <- if (ok) basename(f) else NULL
  } else if (cls == "Output") {
    base$note <- "computed variable added to the data set in jamovi; not exported by the runner"
  } else if (inherits(x, "Group") || inherits(x, "Array")) {
    kids <- jmv_kids(x)
    if (!is.null(kids)) base$items <- unname(lapply(kids, function(k) jmv_walk(k, outdir, analysis, counter)))
  }
  base
}

# Returns a list; status is "ok" or "error" (never throws).
jmv_run <- function(module, analysis, opts, data, outdir, timeout = 600, data_file = NA) {
  dir.create(outdir, showWarnings = FALSE, recursive = TRUE)
  out <- list(module = module, analysis = analysis, status = "error", r_version = as.character(getRversion()),
              run_at = format(Sys.time(), "%Y-%m-%dT%H:%M:%S%z"), options = opts, data_file = data_file, n_rows = nrow(data))
  warns <- character(); t0 <- Sys.time()
  r <- tryCatch({
    suppressMessages(library(module, character.only = TRUE))
    out$module_version <- as.character(packageVersion(module))
    ex <- getNamespaceExports(module)
    fname <- if (analysis %in% ex) analysis else ex[tolower(ex) == tolower(analysis)][1]   # e.g. jmv analysis "anova" is exported as "ANOVA"
    if (!is.na(fname) && is.function(getExportedValue(module, fname))) {
      out$r_function <- fname
      fn <- getExportedValue(module, fname); fm <- formals(fn)
    } else {                       # modules built without the R wrapper: use the Options/Class pair, as jamovi itself does
      cn <- paste0(analysis, "Class"); on <- paste0(analysis, "Options")
      if (!(cn %in% ex && on %in% ex)) stop("'", analysis, "' is not an exported analysis of ", module)
      OptC <- getExportedValue(module, on); AnC <- getExportedValue(module, cn)
      fm <- formals(OptC$public_methods$initialize)
      fn <- function(data = NULL, ...) { an <- AnC$new(options = OptC$new(...), data = data); an$run(); an$results }
    }
    unknown <- setdiff(names(opts), names(fm))
    if (length(unknown)) stop("unknown options for ", analysis, ": ", paste(unknown, collapse = ", "))
    nodef <- setdiff(names(fm)[vapply(fm, function(z) identical(z, quote(expr = )), logical(1))], c("data", "formula", names(opts)))   # `formula` is an optional alternative interface in jmv; NULL breaks it
    call <- c(if ("data" %in% names(formals(fn))) list(data = data), opts, setNames(rep(list(NULL), length(nodef)), nodef))
    setTimeLimit(elapsed = timeout, transient = TRUE); on.exit(setTimeLimit(), add = TRUE)
    withCallingHandlers(do.call(fn, call), warning = function(w) { warns <<- c(warns, conditionMessage(w)); invokeRestart("muffleWarning") })
  }, error = function(e) e)
  out$elapsed_sec <- round(as.numeric(difftime(Sys.time(), t0, units = "secs")), 2); out$warnings <- warns
  if (inherits(r, "error")) {
    msg <- conditionMessage(r)
    out$error <- msg
    out$error_class <- if (grepl("reached elapsed time limit", msg)) "timeout" else if (grepl("unknown options", msg)) "bad_options" else if (grepl("there is no package|could not find function|not an exported analysis|cannot be loaded", msg)) "missing_dependency" else "analysis_error"
    return(out)
  }
  counter <- new.env(); counter$n <- 0; counter$refs <- character()
  rr <- .priv(r, ".refs"); if (length(rr)) counter$refs <- as.character(rr)
  out$results <- tryCatch(unname(lapply(jmv_kids(r), function(k) jmv_walk(k, outdir, analysis, counter))), error = function(e) { out$error <<- paste("result extraction:", conditionMessage(e)); NULL })
  out$refs <- as.list(counter$refs)
  out$status <- if (is.null(out$error)) "ok" else "error"
  if (!is.null(out$error)) out$error_class <- "extraction_error"
  out
}

jmv_write <- function(res, outdir) {
  f <- file.path(outdir, "results.json")
  write(toJSON(res, auto_unbox = TRUE, null = "null", na = "null", digits = NA, pretty = TRUE), f)
  f
}
