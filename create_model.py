#!/usr/bin/env python3
"""
Simple script to generate model.pkl - run this if the model file doesn't exist.
"""
import pickle
import numpy as np
from sklearn.tree import DecisionTreeClassifier

# Generate training data
np.random.seed(42)
locations = ['New York', 'London', 'Tokyo', 'Paris', 'Berlin']
location_mapping = {loc: idx for idx, loc in enumerate(locations)}

# Create sample features
n_samples = 1000
location_encoded = np.random.randint(0, 5, n_samples)
values = np.random.uniform(0, 200, n_samples)

X = np.column_stack([location_encoded, values])

# Create labels: high risk if value > 100 AND location is NY (0) or London (1)
y = np.array([
    1 if (val > 100 and loc in [0, 1]) else 0
    for loc, val in zip(location_encoded, values)
])

# Train model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# Save
model_data = {
    'model': model,
    'location_mapping': location_mapping,
    'feature_names': ['location_encoded', 'value']
}

with open('model.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print(f"✓ Model trained and saved to model.pkl")
print(f"  Training accuracy: {model.score(X, y):.1%}")
print(f"  Location mapping: {location_mapping}")
