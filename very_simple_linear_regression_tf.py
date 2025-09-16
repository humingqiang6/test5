import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import tensorflow as tf
tf.config.threading.set_inter_op_parallelism_threads(1)
tf.config.threading.set_intra_op_parallelism_threads(1)

import numpy as np

print("TensorFlow version:", tf.__version__)

# Simple linear regression with normal equations (no training loop)
# Generate synthetic data
np.random.seed(42)
X = np.random.randn(10, 1).astype(np.float32)
y = (2 * X + 1 + 0.1 * np.random.randn(10, 1).astype(np.float32)).flatten()  # y = 2x + 1 + noise

# Using TensorFlow to solve linear regression directly
# Add bias column to X
X_with_bias = np.column_stack([np.ones_like(X), X.flatten()])

# Normal equation: theta = (X^T * X)^(-1) * X^T * y
X_transpose = tf.transpose(X_with_bias)
theta = tf.linalg.inv(X_transpose @ X_with_bias) @ X_transpose @ y

print("Learned parameters (bias, weight):", theta.numpy())

# Create a simple model with these parameters
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,), use_bias=True)
])

# Set the weights manually
model.layers[0].set_weights([theta[1:].numpy().reshape(1, 1), theta[0].numpy().reshape(1,)])

print("Model Summary:")
model.summary()

# Test prediction
test_input = np.array([[0.5]], dtype=np.float32)
prediction = model(test_input)
print(f"Prediction for input 0.5: {prediction.numpy()[0][0]}")

# Save the model
model.save('simple_linear_regression_model.h5')
print("\nModel saved as 'simple_linear_regression_model.h5'")