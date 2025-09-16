import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import tensorflow as tf
tf.config.threading.set_inter_op_parallelism_threads(1)
tf.config.threading.set_intra_op_parallelism_threads(1)

import numpy as np

print("TensorFlow version:", tf.__version__)

# Create a simple model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(1,))
])

# Compile the model
model.compile(
    optimizer='sgd',
    loss='mean_squared_error'
)

print("Model created successfully!")
print("Model Summary:")
model.summary()

# Save the model without training
model.save('untrained_linear_regression_model.h5')
print("\nUntrained model saved as 'untrained_linear_regression_model.h5'")