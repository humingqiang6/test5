# Load necessary library
library(ggplot2)

# Create sample data
data <- data.frame(
  category = c("A", "B", "C", "D", "E"),
  values = c(23, 45, 56, 78, 32)
)

# Create bar plot
p <- ggplot(data, aes(x = category, y = values)) +
  geom_bar(stat = "identity", fill = "steelblue") +
  labs(title = "Sample Bar Plot", x = "Category", y = "Values") +
  theme_minimal()

# Save the plot to a file
output_filename <- paste0("bar_plot_", Sys.time(), ".png")
output_filename <- gsub(" ", "_", output_filename)
output_filename <- gsub(":", "-", output_filename)
ggsave(output_filename, plot = p, width = 8, height = 6, dpi = 300)

# Print the name of the saved file
print(paste("Plot saved as:", output_filename))