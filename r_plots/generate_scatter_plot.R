# Generate random data
set.seed(123)  # For reproducibility
x <- rnorm(100, mean = 50, sd = 10)
y <- 2 * x + rnorm(100, mean = 0, sd = 5)

# Generate a random filename
random_name <- paste0("scatter_plot_", format(Sys.time(), "%Y%m%d_%H%M%S"), "_", sample(1000:9999, 1))
filename <- paste0("/workspace/r_plots/", random_name, ".png")

# Create the scatter plot and save to file
png(filename, width = 800, height = 600)
plot(x, y, 
     main = "Random Scatter Plot", 
     xlab = "X Values", 
     ylab = "Y Values",
     pch = 19, 
     col = "blue")
# Add a trend line
abline(lm(y ~ x), col = "red", lwd = 2)
dev.off()

# Print the filename to console
cat("Scatter plot saved to:", filename, "\n")