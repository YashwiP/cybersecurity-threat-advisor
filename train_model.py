import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
data = pd.read_csv("dataset.csv")

# Features (inputs)
X = data[['failed_logins','unusual_ip','malware_detected','traffic_spike']]

# Target (output)
y = data['threat']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Create model
model = RandomForestClassifier()

# Train model
model.fit(X_train, y_train)

# Save trained model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained successfully!")