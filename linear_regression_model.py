import tensorflow as tf
import numpy as np

# Generate synthetic data for linear regression
# y = 2*x + 1 + noise
np.random.seed(0)
x_train = np.random.rand(100, 1).astype(np.float32)
y_train = 2 * x_train + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)

# Create a simple linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])
])

# Compile the model
model.compile(
    optimizer='sgd',
    loss='mean_squared_error'
)

# Train the model
model.fit(x_train, y_train, epochs=100, verbose=0)

# Save the trained model
model.save('linear_regression_model.h5')

print("Model generated and saved as 'linear_regression_model.h5'")
print(f"Model parameters: weights = {model.layers[0].get_weights()[0]}, bias = {model.layers[0].get_weights()[1]}")