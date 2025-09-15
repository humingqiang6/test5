# R Script to Load CSV and Print Summary Statistics
# Generate a random dataset for demonstration
set.seed(123)  # For reproducibility
data <- data.frame(
  ID = 1:100,
  Age = sample(18:80, 100, replace = TRUE),
  Income = rnorm(100, 50000, 15000),
  Score = runif(100, 0, 100)
)

# Save the generated data to a CSV file
write.csv(data, "sample_data.csv", row.names = FALSE)

# Load the CSV file
loaded_data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(loaded_data))

# Additional statistics
print(paste("Number of observations:", nrow(loaded_data)))
print(paste("Number of variables:", ncol(loaded_data)))