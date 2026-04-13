import pandas as pd
import json
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import pickle

# Load dataset
data_path = os.environ.get('DATA_PATH', 'data/winequality_v2.csv')
df = pd.read_csv(data_path, sep=';')

# Features and target
X = df.drop('quality', axis=1)
y = df['quality']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)

# Print metrics
print("="*50)
print("2022bcd0055 - Wine Quality Model Metrics")
print("="*50)
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 Score: {f1:.4f}")
print("="*50)

# Save metrics to JSON
metrics = {
    "student_id": "2022bcd0055",
    "accuracy": round(accuracy, 4),
    "precision": round(precision, 4),
    "recall": round(recall, 4),
    "f1_score": round(f1, 4)
}

os.makedirs('outputs', exist_ok=True)
with open('outputs/metrics.json', 'w') as f:
    json.dump(metrics, f, indent=2)

# Save model
with open('outputs/model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model and metrics saved to outputs/")

