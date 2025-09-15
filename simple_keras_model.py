import numpy as np

# Simple neural network implementation with one dense layer
class SimpleDenseLayer:
    def __init__(self, input_size, output_size):
        # Initialize weights and biases randomly
        self.weights = np.random.randn(input_size, output_size) * 0.1
        self.biases = np.random.randn(output_size) * 0.1
    
    def relu(self, x):
        return np.maximum(0, x)
    
    def forward(self, inputs):
        # Linear transformation
        z = np.dot(inputs, self.weights) + self.biases
        # Activation function
        return self.relu(z)

# Create an instance of our simple dense layer
input_size = 5
output_size = 10
dense_layer = SimpleDenseLayer(input_size, output_size)

# Test with sample input
sample_input = np.random.randn(1, input_size)
output = dense_layer.forward(sample_input)

print("Simple Dense Layer Model")
print(f"Input shape: {sample_input.shape}")
print(f"Output shape: {output.shape}")
print(f"Weights shape: {dense_layer.weights.shape}")
print(f"Biases shape: {dense_layer.biases.shape}")
print("Model created successfully!")