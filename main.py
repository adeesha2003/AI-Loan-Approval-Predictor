import os

print("=" * 50)
print("AI Loan Approval Predictor")
print("=" * 50)

# Create CSV file if it does not exist
if not os.path.exists("loan_data.csv"):
    with open("loan_data.csv", "w") as file:
        file.write(
            "Name,Age,Income,CreditScore,"
            "LoanAmount,EmploymentYears,Status\n"
        )

# Main applicant loop
while True:

    # Get applicant name
    name = input("\nEnter applicant name: ")

    # Get applicant age
    while True:
        age = int(input("Enter age: "))

        if age >= 18:
            break
        else:
            print("Applicant must be at least 18 years old.")

    # Get monthly income
    while True:
        income = float(input("Enter monthly income: "))

        if income > 0:
            break
        else:
            print("Income must be greater than 0.")

    # Get credit score
    while True:
        credit_score = int(
            input("Enter credit score (300-850): ")
        )

        if 300 <= credit_score <= 850:
            break
        else:
            print("Credit score must be between 300 and 850.")

    # Get loan amount
    while True:
        loan_amount = float(input("Enter loan amount: "))

        if loan_amount > 0:
            break
        else:
            print("Loan amount must be greater than 0.")

    # Get employment years
    while True:
        employment_years = int(
            input("Enter employment years: ")
        )

        if employment_years >= 0:
            break
        else:
            print("Employment years cannot be negative.")

    # Get known loan status for training data
    while True:
        status = input(
            "Enter loan status (Approved/Rejected): "
        ).strip().lower()

        if status == "approved":
            status = "Approved"
            break

        elif status == "rejected":
            status = "Rejected"
            break

        else:
            print("Please enter Approved or Rejected.")

    # Display application summary
    print("\n" + "=" * 50)
    print("Loan Application Summary")
    print("=" * 50)
    print("Applicant Name   :", name)
    print("Age              :", age)
    print("Monthly Income   :", income)
    print("Credit Score     :", credit_score)
    print("Loan Amount      :", loan_amount)
    print("Employment Years :", employment_years)
    print("Status           :", status)

    # Save applicant data to CSV
    with open("loan_data.csv", "a") as file:
        file.write(
            f"{name},{age},{income},{credit_score},"
            f"{loan_amount},{employment_years},{status}\n"
        )

    print("\nApplicant data saved successfully.")

    # Ask whether to add another applicant
    choice = input(
        "\nDo you want to add another applicant? (y/n): "
    )

    if choice.lower() == "n":
        print("\nThank you for using the system!")
        break