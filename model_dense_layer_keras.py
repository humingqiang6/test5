import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# Create a simple Keras model with one dense layer
# Note: This is a model definition only, not intended to be executed without proper TensorFlow installation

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

# This function would create and return the model
# model = create_model()
# model.summary()