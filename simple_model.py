from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_classification
import joblib

# Create a simple dataset
X, y = make_classification(n_samples=100, n_features=5, n_classes=2, random_state=42)

# Create a simple model with one layer (logistic regression)
model = LogisticRegression()

# Train the model
model.fit(X, y)

# Save the model
joblib.dump(model, 'simple_model.pkl')

print("Simple model created and saved successfully!")