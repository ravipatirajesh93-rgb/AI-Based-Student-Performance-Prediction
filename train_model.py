
import pandas as pd
import pickle
from ml_model import KNNClassifier

# Load dataset
data = pd.read_csv("students.csv")

features = [
    "Study_Hours",
    "Attendance",
    "Previous_Marks",
    "Assignments_Completed",
    "Sleep_Hours"
]

X = data[features].values.tolist()
y = data["Result"].tolist()

# Split dataset
split = int(len(X) * 0.8)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

# Train KNN model
model = KNNClassifier(k=5)
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = sum(
    actual == predicted
    for actual, predicted in zip(y_test, predictions)
) / len(y_test)

print("Model Training Completed!")
print("Algorithm: K-Nearest Neighbors")
print("Accuracy:", round(accuracy * 100, 2), "%")

# Save model
with open("student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")
