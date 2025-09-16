import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suppress TensorFlow logs
import tensorflow as tf

# Disable GPU completely
tf.config.experimental.set_visible_devices([], 'GPU')

import numpy as np

# Generate sample data for linear regression
# y = 3x + 2 + noise
np.random.seed(42)
x_data = np.random.randn(100).astype(np.float32)
y_data = 3 * x_data + 2 + np.random.normal(0, 0.1, 100).astype(np.float32)

# Create TensorFlow dataset
dataset = tf.data.Dataset.from_tensor_slices((x_data, y_data))
dataset = dataset.batch(10)

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,))
])

# Compile the model
model.compile(
    optimizer='sgd',
    loss='mean_squared_error',
    metrics=['mean_absolute_error']
)

# Train the model
print("Training the linear regression model...")
history = model.fit(dataset, epochs=100, verbose=0)

# Evaluate the model
loss, mae = model.evaluate(dataset, verbose=0)
print(f"Final Loss: {loss:.4f}")
print(f"Mean Absolute Error: {mae:.4f}")

# Get the learned weights
weights, bias = model.layers[0].get_weights()
print(f"Learned Weight: {weights[0][0]:.4f}")
print(f"Learned Bias: {bias[0]:.4f}")

# Save the model
model.save('linear_regression_model.h5')
print("Model saved as 'linear_regression_model.h5'")