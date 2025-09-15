"""
Keras Model with One Dense Layer
This script defines a simple Keras model with one dense layer.
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Create a simple Keras model with one dense layer
def create_model():
    model = keras.Sequential([
        layers.Dense(10, activation='relu', input_shape=(5,)),  # Dense layer with 10 units
        layers.Dense(1, activation='sigmoid')  # Output layer for binary classification
    ])
    
    # Compile the model
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
    
    return model

if __name__ == "__main__":
    # Create the model
    model = create_model()
    
    # Display model summary
    model.summary()
    
    print("Model definition completed successfully!")