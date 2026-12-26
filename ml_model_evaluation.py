
import numpy as np
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
    classification_report
)
from sklearn.dummy import DummyClassifier

print("Scikit-learn Version:", sklearn.__version__)

# Sample dataset
X = np.array([
    [80, 85], [60, 65], [90, 95], [45, 50],
    [75, 80], [55, 60], [88, 92], [40, 45],
    [82, 87], [50, 55], [95, 98], [65, 70],
    [78, 82], [35, 40], [92, 96], [58, 62],
    [85, 88], [48, 52], [91, 94], [62, 68]
])

y = np.array([
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0,
    1, 0, 1, 0, 1, 0, 1, 0, 1, 0
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Baseline model
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)

# Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Evaluation
print("\nBaseline Accuracy:",
      accuracy_score(y_test, baseline_predictions))

print("Model Accuracy:",
      accuracy_score(y_test, predictions))

print("Precision:",
      precision_score(y_test, predictions, zero_division=0))

print("Recall:",
      recall_score(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nDataset: 20 synthetic samples")
print("Results are illustrative, not real-world evidence.")
