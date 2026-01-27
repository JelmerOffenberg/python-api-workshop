import pickle
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from datetime import datetime, timedelta

# Generate synthetic training data
np.random.seed(42)
n_samples = 1000

# Generate features matching the schema
identifiers = np.arange(1, n_samples + 1)
timestamps = [datetime.now() - timedelta(days=np.random.randint(0, 365)) for _ in range(n_samples)]
locations = np.random.choice(['New York', 'London', 'Tokyo', 'Paris', 'Berlin'], n_samples)
values = np.random.uniform(0, 200, n_samples)
descriptions = [f"Sample {i}" for i in range(n_samples)]

# Create feature matrix for the model
# We'll use location (encoded) and value as features
location_mapping = {'New York': 0, 'London': 1, 'Tokyo': 2, 'Paris': 3, 'Berlin': 4}
location_encoded = np.array([location_mapping[loc] for loc in locations])

X = np.column_stack([location_encoded, values])

# Create target variable (risk level based on rules)
# High risk: value > 100 AND (location is New York or London)
y = np.array([
    1 if (val > 100 and loc in ['New York', 'London']) else 0
    for val, loc in zip(values, locations)
])

# Train the model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# Save the model and location mapping
model_data = {
    'model': model,
    'location_mapping': location_mapping,
    'feature_names': ['location_encoded', 'value']
}

with open('model.pkl', 'wb') as f:
    pickle.dump(model_data, f)

print(f"Model trained on {n_samples} samples")
print(f"Training accuracy: {model.score(X, y):.2%}")
print(f"Model saved to model.pkl")
print(f"\nLocation mapping: {location_mapping}")
print(f"Target classes: 0 = low_risk, 1 = high_risk")
