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
