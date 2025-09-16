import numpy as np

# Simple neural network implementation with one dense layer
class SimpleDenseLayer:
    def __init__(self, input_size, output_size, activation='relu'):
        self.weights = np.random.randn(input_size, output_size) * 0.1
        self.bias = np.zeros((1, output_size))
        self.activation = activation
    
    def relu(self, x):
        return np.maximum(0, x)
    
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))  # Clipping to prevent overflow
    
    def forward(self, inputs):
        self.inputs = inputs
        self.z = np.dot(inputs, self.weights) + self.bias
        
        if self.activation == 'relu':
            self.output = self.relu(self.z)
        elif self.activation == 'sigmoid':
            self.output = self.sigmoid(self.z)
        else:
            self.output = self.z
        return self.output

# Create a model with one dense layer
input_size = 5
output_size = 10

# Initialize the dense layer
dense_layer = SimpleDenseLayer(input_size, output_size, activation='relu')

# Test the layer with some sample data
sample_input = np.random.randn(3, input_size)  # 3 samples, 5 features each
output = dense_layer.forward(sample_input)

print("Input shape:", sample_input.shape)
print("Output shape:", output.shape)
print("Model with one dense layer created successfully!")
print("\nSample output:")
print(output)