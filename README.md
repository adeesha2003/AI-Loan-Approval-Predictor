# AI Loan Approval Predictor

A Machine Learning project that predicts whether a loan application should be **Approved** or **Rejected** based on applicant information.

---

## Project Description

The AI Loan Approval Predictor is a simple Machine Learning application developed using **Python** and **Scikit-learn**.

The system analyzes applicant information such as age, monthly income, credit score, loan amount, and employment years to predict loan approval status using a Decision Tree Classifier.

This project was created to practice the complete Machine Learning workflow, including data collection, data analysis, model training, evaluation, and prediction.

---

## Features

- Add loan applicant information
- Store applicant data in a CSV file
- Analyze loan application data
- Generate a realistic dataset automatically
- Train a Decision Tree Machine Learning model
- Predict loan approval status
- Display prediction confidence
- Show Feature Importance
- Generate Confusion Matrix
- Visualize Decision Tree

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib

---

## Input Features

The model uses the following features:

- Age
- Monthly Income
- Credit Score
- Loan Amount
- Employment Years

---

## Target Variable

- Approved
- Rejected

---

## Machine Learning Workflow

```
Collect Data
      ↓
Store in CSV
      ↓
Analyze Dataset
      ↓
Generate Dataset
      ↓
Train/Test Split
      ↓
Train Decision Tree Model
      ↓
Evaluate Accuracy
      ↓
Generate Confusion Matrix
      ↓
Feature Importance
      ↓
Predict New Applicant
```

---

## How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Generate Dataset

```bash
python generate_dataset.py
```

### Analyze Dataset

```bash
python analysis.py
```

### Train Machine Learning Model

```bash
python train_model.py
```

### Add Applicants Manually

```bash
python main.py
```

---

## Sample Output

The project provides:

- Loan Approval Prediction
- Prediction Confidence
- Decision Tree Visualization
- Feature Importance Chart
- Confusion Matrix
- Dataset Analysis

---

## Machine Learning Concepts Used

- Data Collection
- Data Analysis
- CSV Handling
- Feature Selection
- Train/Test Split
- Decision Tree Classification
- Model Evaluation
- Accuracy Score
- Confusion Matrix
- Feature Importance
- Data Visualization

---

## Output Screenshots

### Decision Tree

![Decision Tree](screenshots/decision_tree.png)

---

### Feature Importance

![Feature Importance](screenshots/feature_importance.png)

---

### Confusion Matrix

![Confusion Matrix](screenshots/confusion_matrix.png)