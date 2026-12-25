
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Sample Student Performance Dataset
data = {
    "study_hours": [2, 3, 5, 6, 8, 9, 1, 4, 7, 10,
                    2, 6, 8, 3, 9, 5, 7, 1, 10, 4],
    "attendance": [50, 55, 75, 80, 90, 95, 40, 65, 85, 98,
                   45, 78, 92, 60, 96, 70, 88, 35, 99, 62],
    "previous_score": [40, 45, 65, 70, 85, 90, 30, 55, 80, 95,
                       35, 68, 88, 50, 93, 60, 82, 25, 97, 52],
    "result": ["Fail", "Fail", "Pass", "Pass", "Pass",
               "Pass", "Fail", "Fail", "Pass", "Pass",
               "Fail", "Pass", "Pass", "Fail", "Pass",
               "Pass", "Pass", "Fail", "Pass", "Fail"]
}

df = pd.DataFrame(data)

# Features and target
X = df[["study_hours", "attendance", "previous_score"]]
y = LabelEncoder().fit_transform(df["result"])

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train Machine Learning Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("Machine Learning Model: Student Performance")
print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))
print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Fail", "Pass"],
    zero_division=0
))

# Predict a new student's result
new_student = pd.DataFrame([{
    "study_hours": 7,
    "attendance": 85,
    "previous_score": 78
}])

prediction = model.predict(new_student)[0]

result = LabelEncoder().fit(["Fail", "Pass"]).inverse_transform(
    [prediction]
)[0]

print("\nNew Student Prediction:", result)
