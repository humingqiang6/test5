# R Script to Load CSV and Print Summary Statistics
# Generate a random dataset for demonstration

# Create sample data
set.seed(123)  # For reproducibility
sample_data <- data.frame(
  ID = 1:100,
  Age = sample(18:80, 100, replace = TRUE),
  Income = sample(20000:100000, 100, replace = TRUE),
  Score = rnorm(100, mean = 75, sd = 10)
)

# Write to CSV file
write.csv(sample_data, "sample_data.csv", row.names = FALSE)

# Load the CSV file
data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(data))

# Additional statistics
print("Standard Deviations:")
print(apply(data[,2:4], 2, sd))

print("Correlation Matrix:")
print(cor(data[,2:4]))