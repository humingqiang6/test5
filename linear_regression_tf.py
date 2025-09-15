import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(42)
X = np.random.randn(100, 1)
y = 2 * X + 1 + 0.1 * np.random.randn(100, 1)

# Simple linear regression using least squares
# Add bias column to X
X_with_bias = np.c_[np.ones((X.shape[0], 1)), X]

# Calculate weights using normal equation: w = (X^T * X)^(-1) * X^T * y
weights = np.linalg.inv(X_with_bias.T.dot(X_with_bias)).dot(X_with_bias.T).dot(y)
print(f"Learned weights (bias, slope): {weights.flatten()}")

# Make predictions
y_pred = X_with_bias.dot(weights)

# Plot the results
plt.figure(figsize=(10, 6))
plt.scatter(X, y, label='Data')
plt.plot(X, y_pred, color='red', label='Prediction')
plt.legend()
plt.title('Linear Regression with NumPy')
plt.xlabel('X')
plt.ylabel('y')
plt.savefig('linear_regression_plot.png')

print("Plot saved as 'linear_regression_plot.png'")
print("True relationship: y = 2*X + 1 + noise")