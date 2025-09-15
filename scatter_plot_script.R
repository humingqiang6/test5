# Generate random data
set.seed(123)  # For reproducibility
x <- rnorm(100)
y <- rnorm(100)

# Create a random filename
random_name <- paste0("scatter_plot_", paste(sample(letters, 10, replace = TRUE), collapse = ""))
filename <- paste0(random_name, ".png")

# Create the scatter plot and save to file
png(filename)
plot(x, y, main="Random Scatter Plot", xlab="X Values", ylab="Y Values")
dev.off()

# Print the filename to console
cat("Scatter plot saved to:", filename, "\n")