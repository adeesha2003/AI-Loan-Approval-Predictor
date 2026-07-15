import pandas as pd

# Load dataset
data = pd.read_csv("loan_data.csv")

# Display dataset
print("=" * 50)
print("Loan Dataset")
print("=" * 50)
print(data)

# Income analysis
print("\n" + "=" * 50)
print("Income Analysis")
print("=" * 50)
print(f"Average Income: {data['Income'].mean():.2f}")
print("Highest Income:", data["Income"].max())
print("Lowest Income:", data["Income"].min())

# Credit score analysis
print("\n" + "=" * 50)
print("Credit Score Analysis")
print("=" * 50)
print(
    f"Average Credit Score: "
    f"{data['CreditScore'].mean():.2f}"
)
print(
    "Highest Credit Score:",
    data["CreditScore"].max()
)
print(
    "Lowest Credit Score:",
    data["CreditScore"].min()
)

# Loan amount analysis
print("\n" + "=" * 50)
print("Loan Amount Analysis")
print("=" * 50)
print(
    f"Average Loan Amount: "
    f"{data['LoanAmount'].mean():.2f}"
)
print(
    "Highest Loan Amount:",
    data["LoanAmount"].max()
)
print(
    "Lowest Loan Amount:",
    data["LoanAmount"].min()
)

# Application count
print("\n" + "=" * 50)
print("Loan Status Count")
print("=" * 50)
print("Total Applications:", len(data))

print(
    "Approved Loans:",
    len(data[data["Status"] == "Approved"])
)

print(
    "Rejected Loans:",
    len(data[data["Status"] == "Rejected"])
)