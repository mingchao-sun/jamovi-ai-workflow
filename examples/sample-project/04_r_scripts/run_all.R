# Repeats every analysis of this project, in order. Set the working directory to the project folder first.

# ---- run_001_rdfamily_rddens.R ----
# Run 1: rdfamily::rddens
# Run this with the working directory set to the project folder.
# rdfamily 1.0.0, R 4.6.0
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rddens(
  data = data,
  running = "x",
  cutoff = 0
)
result


# ---- run_002_rdfamily_rdcov.R ----
# Run 2: rdfamily::rdcov
# Run this with the working directory set to the project folder.
# rdfamily 1.0.0, R 4.6.0
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rdcov(
  data = data,
  covs = "age",
  running = "x",
  cutoff = 0
)
result


# ---- run_003_rdfamily_rd.R ----
# Run 3: rdfamily::rd
# Run this with the working directory set to the project folder.
# rdfamily 1.0.0, R 4.6.0
library(rdfamily)
data <- read.csv("data.csv", stringsAsFactors = TRUE)
result <- rdfamily::rd(
  data = data,
  outcome = "y",
  running = "x",
  cutoff = 0
)
result
