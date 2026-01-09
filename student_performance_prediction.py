# Student Performance Prediction System

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("student_data.csv")

# Features and target
X = data[['hours_studied', 'attendance', 'previous_score']]
y = data['result']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model training
model = LogisticRegression()
model.fit(X_train, y_train)

# Model prediction
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy * 100, "%")

# User input for prediction
print("\n--- Student Performance Prediction ---")
hours = float(input("Enter study hours per day: "))
attendance = float(input("Enter attendance percentage: "))
previous = float(input("Enter previous exam score: "))

input_data = np.array([[hours, attendance, previous]])
prediction = model.predict(input_data)

if prediction[0] == 1:
    print("Prediction: Student will PASS")
else:
    print("Prediction: Student will FAIL")
