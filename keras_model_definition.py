"""
Keras Model with One Dense Layer
This script defines a simple Keras model with one dense layer.
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

def create_model():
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
    
    return model

if __name__ == "__main__":
    # Create the model
    model = create_model()
    
    # Display model summary
    model.summary()
    
    # Note: Training and saving code would go here when environment is properly configured
    print("Model definition created successfully!")