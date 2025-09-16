# Simple Linear Regression with NumPy
import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(42)
x = np.random.randn(100)
y = 3 * x + 2 + np.random.normal(0, 0.1, 100)

# Perform linear regression using least squares
A = np.vstack([x, np.ones(len(x))]).T
m, c = np.linalg.lstsq(A, y, rcond=None)[0]

print(f"Linear Regression Model: y = {m:.4f}x + {c:.4f}")

# Plot the data and the fitted line
plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.5, label='Data points')
plt.plot(x, m*x + c, 'r', label=f'Fitted line: y = {m:.4f}x + {c:.4f}')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title('Simple Linear Regression')
plt.savefig('linear_regression_plot.png')
plt.show()

print("Model plot saved as 'linear_regression_plot.png'")