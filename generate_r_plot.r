# Generate a random filename for the R script
random_name <- paste0("plot_", sample(letters, 10, replace = TRUE), collapse = "")
filename <- paste0("/workspace/r_plots/", random_name, ".r")

# R code to create a bar plot
categories <- c("A", "B", "C", "D", "E")
values <- c(23, 45, 56, 78, 32)

# Create the bar plot
barplot(values, names.arg = categories, main = "Sample Bar Plot", xlab = "Categories", ylab = "Values")

# Save the plot to a file (using the same random name for the image)
png_filename <- paste0("/workspace/r_plots/", random_name, ".png")
dev.copy(png, filename = png_filename)
dev.off()

# Save the R code itself to the .r file
sink(filename)
cat("# R script to generate a bar plot\n")
cat("categories <- c(\"A\", \"B\", \"C\", \"D\", \"E\")\n")
cat("values <- c(23, 45, 56, 78, 32)\n")
cat("\n")
cat("# Create the bar plot\n")
cat("barplot(values, names.arg = categories, main = \"Sample Bar Plot\", xlab = \"Categories\", ylab = \"Values\")\n")
cat("\n")
cat("# Save the plot to a PNG file\n")
cat("png_filename <- paste0(\"", random_name, ".png\")\n")
cat("dev.copy(png, filename = png_filename)\n")
cat("dev.off()\n")
sink()