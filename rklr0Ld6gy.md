# Binary Classification Neural Network

A simple PyTorch implementation of a feedforward neural network for binary classification tasks.

## Installation

To use this project, you'll need Python 3.6+ and PyTorch installed. You can install the required dependencies using pip:

```bash
# Clone the repository
git clone https://github.com/yourusername/binary-classifier.git

# Navigate to the project directory
cd binary-classifier

# Install dependencies
pip install torch
```

Alternatively, if you have a requirements.txt file:

```bash
pip install -r requirements.txt
```

## Usage

You can use the `BinaryClassificationNet` class to create and train your own binary classifier:

```python
import torch
from binary_classifier_model import BinaryClassificationNet

# Create a model instance
model = BinaryClassificationNet(input_size=20, hidden_size1=64, hidden_size2=32)

# Create sample input data
batch_size = 32
sample_input = torch.randn(batch_size, 20)

# Forward pass
output = model(sample_input)

print(f"Input shape: {sample_input.shape}")
print(f"Output shape: {output.shape}")
```

For training the model, you would typically use a loss function like Binary Cross Entropy:

```python
import torch.nn as nn

# Define loss function and optimizer
criterion = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Training loop example
for epoch in range(100):
    # Forward pass
    outputs = model(X_train)
    loss = criterion(outputs, y_train)
    
    # Backward pass and optimization
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
```

## Model Architecture

The network consists of:
- Input layer with configurable size
- Two hidden layers with ReLU activation and dropout
- Output layer with single neuron for binary classification

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.