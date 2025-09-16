"""
Keras Model with One Dense Layer
-------------------------------

This is a conceptual representation of a Keras model with one dense layer.
The model structure is defined but not executed.

Model Architecture:
- Input layer: 5 features
- Dense layer: 10 units with ReLU activation
- Output layer: 1 unit with Sigmoid activation

This model would be suitable for binary classification tasks.
"""

# Model definition (conceptual)
model_definition = {
    "layers": [
        {
            "type": "Input",
            "shape": (5,)
        },
        {
            "type": "Dense",
            "units": 10,
            "activation": "relu"
        },
        {
            "type": "Dense",
            "units": 1,
            "activation": "sigmoid"
        }
    ],
    "compiler": {
        "optimizer": "adam",
        "loss": "binary_crossentropy",
        "metrics": ["accuracy"]
    }
}

# Print model structure
def print_model_structure():
    print("Model Structure:")
    for i, layer in enumerate(model_definition["layers"]):
        print(f"  Layer {i}: {layer}")
    
    print("\nCompiler Configuration:")
    for key, value in model_definition["compiler"].items():
        print(f"  {key}: {value}")

if __name__ == "__main__":
    print_model_structure()