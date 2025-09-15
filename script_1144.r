# Load necessary library
# install.packages("readr") # Uncomment if you need to install the package
library(readr)

# Load CSV file (replace 'data.csv' with your actual file path)
# For this example, we'll create a sample dataset
data <- data.frame(
  ID = 1:100,
  Age = sample(18:80, 100, replace = TRUE),
  Income = sample(20000:100000, 100, replace = TRUE),
  Score = rnorm(100, mean = 75, sd = 10)
)

# Save the sample data to a CSV file
write.csv(data, "sample_data.csv", row.names = FALSE)

# Load the CSV file
loaded_data <- read.csv("sample_data.csv")

# Print summary statistics
print("Summary Statistics:")
print(summary(loaded_data))

# Print structure of the data
print("Data Structure:")
print(str(loaded_data))

# Print first few rows
print("First 6 rows:")
print(head(loaded_data))