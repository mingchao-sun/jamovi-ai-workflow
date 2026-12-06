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
