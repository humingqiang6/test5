import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np

# Create a Sequential model
model = keras.Sequential()

# Add one dense layer with 10 units and ReLU activation
# Input shape is 5 features
model.add(layers.Dense(10, activation='relu', input_shape=(5,)))

# Add an output layer for regression (1 unit)
model.add(layers.Dense(1))

# Compile the model
model.compile(optimizer='adam', 
              loss='mean_squared_error',
              metrics=['mae'])

# Display model summary
model.summary()

# Generate some dummy data for demonstration
x_train = np.random.random((100, 5))
y_train = np.random.random((100, 1))

# Train the model for a few epochs
model.fit(x_train, y_train, epochs=5, verbose=1)

# Save the model
model.save('my_model.h5')

print("Model created and saved successfully!")