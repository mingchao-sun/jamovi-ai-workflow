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
