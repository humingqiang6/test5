import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress all TensorFlow logs
import tensorflow as tf
import numpy as np

# Disable all GPUs
try:
    # Get the list of GPUs and disable them
    gpus = tf.config.experimental.list_physical_devices('GPU')
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)
        tf.config.experimental.set_virtual_device_configuration(
            gpu,
            [tf.config.experimental.VirtualDeviceConfiguration(memory_limit=1024)])
    # Set visible devices to CPU only
    tf.config.set_visible_devices([], 'GPU')
    print("GPU disabled successfully")
except Exception as e:
    print(f"Error disabling GPU: {e}")

# Generate sample data for linear regression
# y = 3x + 2 + noise
np.random.seed(42)
x_data = np.random.randn(100).astype(np.float32)
y_data = 3 * x_data + 2 + np.random.normal(0, 0.1, 100).astype(np.float32)

# Create a simple model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,))
])

# Compile the model
model.compile(
    optimizer='sgd',
    loss='mean_squared_error'
)

# Train the model
print("Training the linear regression model...")
model.fit(x_data, y_data, epochs=100, verbose=0)

# Evaluate the model
loss = model.evaluate(x_data, y_data, verbose=0)
print(f"Final Loss: {loss:.4f}")

# Get the learned weights
weights, bias = model.layers[0].get_weights()
print(f"Learned Weight: {weights[0][0]:.4f}")
print(f"Learned Bias: {bias[0]:.4f}")

# Save the model
model.save('simple_linear_regression_model.h5')
print("Model saved as 'simple_linear_regression_model.h5'")