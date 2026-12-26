
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Sample student performance dataset
X = np.array([
    [80, 85], [60, 65], [90, 95], [45, 50],
    [75, 80], [55, 60], [88, 92], [40, 45],
    [82, 87], [50, 55], [95, 98], [65, 70],
    [78, 82], [35, 40], [92, 96], [58, 62]
])

# 1 = Pass, 0 = Needs Improvement
y = np.array([
    1, 0, 1, 0, 1, 0, 1, 0,
    1, 0, 1, 0, 1, 0, 1, 0
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train ML model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, predictions)

print("MACHINE LEARNING MODEL")
print("----------------------")
print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Predict a new student's result
new_student = scaler.transform([[85, 90]])
result = model.predict(new_student)

print("New Student Prediction:",
      "Pass" if result[0] == 1 else "Needs Improvement")
