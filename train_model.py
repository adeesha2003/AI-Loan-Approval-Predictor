import os

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Create folder for generated charts
os.makedirs("screenshots", exist_ok=True)

# Load dataset
data = pd.read_csv("loan_data.csv")

print("=" * 50)
print("Loan Dataset Preview")
print("=" * 50)
print(data.head())

# Select input features
X = data[
    [
        "Age",
        "Income",
        "CreditScore",
        "LoanAmount",
        "EmploymentYears"
    ]
]

# Select prediction target
y = data["Status"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data:", len(X_train))
print("Testing Data:", len(X_test))

# Create Decision Tree model
model = DecisionTreeClassifier(
    max_depth=4,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict testing data
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("\n" + "=" * 50)
print("Model Evaluation")
print("=" * 50)

print("\nActual Results:")
print(y_test.to_list())

print("\nPredicted Results:")
print(predictions)

print(f"\nAccuracy: {accuracy * 100:.2f}%")

# Create confusion matrix
labels = ["Approved", "Rejected"]

cm = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

print("\nConfusion Matrix:")
print(cm)

# Display and save confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=labels
)

display.plot()
plt.title("Loan Approval Confusion Matrix")
plt.tight_layout()
plt.savefig(
    "screenshots/confusion_matrix.png",
    dpi=300
)
plt.show()

# Feature importance
importance = model.feature_importances_

print("\n" + "=" * 50)
print("Feature Importance")
print("=" * 50)

for feature, score in zip(X.columns, importance):
    print(f"{feature}: {score:.4f}")

# Feature importance bar chart
plt.figure(figsize=(9, 5))
plt.bar(X.columns, importance)
plt.title("Loan Approval Feature Importance")
plt.xlabel("Features")
plt.ylabel("Importance Score")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(
    "screenshots/feature_importance.png",
    dpi=300
)
plt.show()

# Decision Tree visualization
plt.figure(figsize=(18, 10))

plot_tree(
    model,
    feature_names=X.columns,
    class_names=model.classes_,
    filled=True,
    rounded=True,
    fontsize=9
)

plt.title("Loan Approval Decision Tree")
plt.tight_layout()
plt.savefig(
    "screenshots/decision_tree.png",
    dpi=300
)
plt.show()

# New applicant prediction
print("\n" + "=" * 50)
print("New Applicant Prediction")
print("=" * 50)

age = int(input("Enter applicant age: "))
income = float(input("Enter monthly income: "))
credit_score = int(
    input("Enter credit score (300-850): ")
)
loan_amount = float(input("Enter loan amount: "))
employment_years = int(
    input("Enter employment years: ")
)

# Create DataFrame with the same feature names
new_applicant = pd.DataFrame(
    {
        "Age": [age],
        "Income": [income],
        "CreditScore": [credit_score],
        "LoanAmount": [loan_amount],
        "EmploymentYears": [employment_years]
    }
)

# Make prediction
prediction = model.predict(new_applicant)[0]

# Get prediction probabilities
probabilities = model.predict_proba(new_applicant)[0]

# Find confidence of selected prediction
prediction_index = list(model.classes_).index(prediction)
confidence = probabilities[prediction_index] * 100

print("\n" + "=" * 50)
print("Prediction Result")
print("=" * 50)
print("Loan Status :", prediction)
print(f"Confidence  : {confidence:.2f}%")