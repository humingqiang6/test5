import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import tensorflow as tf
tf.config.threading.set_inter_op_parallelism_threads(1)
tf.config.threading.set_intra_op_parallelism_threads(1)

import numpy as np

# Generate synthetic data for linear regression
np.random.seed(42)
X = np.random.randn(50, 1).astype(np.float32)
y = 2 * X + 1 + 0.1 * np.random.randn(50, 1).astype(np.float32)  # y = 2x + 1 + noise

# Create TensorFlow model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,))
])

# Compile the model
model.compile(
    optimizer='sgd',
    loss='mean_squared_error'
)

print("Model Summary:")
model.summary()

# Train the model
print("\nTraining the model...")
history = model.fit(X, y, epochs=20, verbose=1)

# Evaluate the model
print("\nEvaluating the model...")
loss = model.evaluate(X, y, verbose=0)
print(f"Loss: {loss}")

# Make predictions
print("\nMaking predictions...")
predictions = model.predict(X[:3])
print("Predictions for first 3 samples:")
for i in range(3):
    print(f"Input: {X[i][0]:.2f}, Prediction: {predictions[i][0]:.2f}, Actual: {y[i][0]:.2f}")

# Save the model
model.save('linear_regression_model.h5')
print("\nModel saved as 'linear_regression_model.h5'")