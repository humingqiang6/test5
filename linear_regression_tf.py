import tensorflow as tf
import numpy as np

# Generate some sample data for linear regression
np.random.seed(42)
X = np.random.randn(100, 1).astype(np.float32)
y = 2 * X + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)

# Create a TensorFlow dataset
dataset = tf.data.Dataset.from_tensor_slices((X, y))
dataset = dataset.shuffle(buffer_size=100).batch(32)

# Define the linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,))
])

# Compile the model
model.compile(
    optimizer='adam',
    loss='mean_squared_error',
    metrics=['mean_absolute_error']
)

# Display model summary
print("Model Summary:")
model.summary()

# Train the model
print("\nTraining the model...")
history = model.fit(dataset, epochs=100, verbose=0)

# Evaluate the model
print("\nModel trained. Final loss:", history.history['loss'][-1])

# Make a prediction
sample_input = np.array([[5.0]], dtype=np.float32)
prediction = model.predict(sample_input)
print(f"\nPrediction for input {sample_input[0][0]}: {prediction[0][0]}")

# Save the model
model.save('linear_regression_model.h5')
print("\nModel saved as 'linear_regression_model.h5'")