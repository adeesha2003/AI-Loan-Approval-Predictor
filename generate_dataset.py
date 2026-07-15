import random
import pandas as pd

random.seed(42)

records = []

for i in range(1, 121):
    age = random.randint(20, 55)
    income = random.randint(25000, 180000)
    credit_score = random.randint(350, 850)
    loan_amount = random.randint(200000, 1500000)
    employment_years = random.randint(0, 20)

    # Score used to create more realistic loan decisions
    approval_score = 0

    if credit_score >= 700:
        approval_score += 3
    elif credit_score >= 600:
        approval_score += 1
    else:
        approval_score -= 2

    if income >= 100000:
        approval_score += 3
    elif income >= 60000:
        approval_score += 1
    else:
        approval_score -= 2

    if employment_years >= 5:
        approval_score += 2
    elif employment_years >= 2:
        approval_score += 1
    else:
        approval_score -= 1

    if loan_amount <= income * 8:
        approval_score += 2
    elif loan_amount <= income * 12:
        approval_score += 0
    else:
        approval_score -= 2

    if age >= 25:
        approval_score += 1

    # Add a little randomness so the dataset is not too perfect
    approval_score += random.choice([-1, 0, 0, 0, 1])

    if approval_score >= 3:
        status = "Approved"
    else:
        status = "Rejected"

    records.append(
        {
            "Name": f"Applicant{i:03}",
            "Age": age,
            "Income": income,
            "CreditScore": credit_score,
            "LoanAmount": loan_amount,
            "EmploymentYears": employment_years,
            "Status": status
        }
    )

data = pd.DataFrame(records)

data.to_csv("loan_data.csv", index=False)

print("=" * 50)
print("Dataset generated successfully!")
print("=" * 50)
print("Total Records:", len(data))
print("\nStatus Count:")
print(data["Status"].value_counts())