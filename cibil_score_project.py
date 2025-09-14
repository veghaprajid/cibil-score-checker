print("==== WELCOME TO CIBIL SCORE CHECKER ====")
target = 750

while True:
    ask_user = input("Do you want to know your eligibility or type [DONE] to finish: ").lower()

    if ask_user in ["done", "no"]:
        print("THANK YOU for using CIBIL SCORE CHECKER!")
        break

    score_input = input("Enter your three-digit CIBIL score (300 to 900): ")

    if not score_input.isdigit():
        print("Invalid input! Please enter numbers only.")
        continue

    score = int(score_input)

    if 300 <= score <= 579:
        print("\n===== SUMMARY =====")
        print("Your credit score status: Poor")
        print("Loan eligibility: Not Eligible")
        print("How to improve credit score:")
        print("- Pay all your bills on time")
        print("- Review your credit report for errors")
        print(f"You need {target - score} more points to reach the next category")

    elif 580 <= score <= 669:
        print("\n===== SUMMARY =====")
        print("Your credit score status: Fair")
        print("Loan eligibility: Not Eligible")
        print("How to improve your credit score:")
        print("- Continue paying bills on time")
        print("- Maintain older accounts to build credit history")
        print(f"You need {target - score} more points to reach the next category")

    elif 670 <= score <= 749:
        print("\n===== SUMMARY =====")
        print("Your credit score status: Average")
        print("Loan eligibility: Not Eligible")
        print("How to improve your credit score:")
        print("- Pay bills on time or early")
        print("- Keep credit usage low")
        print(f"You need {target - score} more points to reach the next category")

    elif 750 <= score <= 900:
        print("\n===== SUMMARY =====")
        print("Your credit score status: Excellent")
        print("Loan eligibility: Highly Eligible")
        print("How to maintain your credit score:")
        print("- Pay all bills on time")
        print("- Avoid unnecessary debts")
        print("- Keep credit utilization low")

        loan_advice = input("\nWould you like to check available loan categories? (yes/no): ").lower()
        if loan_advice == "yes":
            print("\nAvailable Loan Categories:")
            print("1. Personal Loan")
            print("2. Education Loan")
            print("3. Business Loan")

            choice = input("Enter your choice (1/2/3): ")

            if choice == "1":  # Personal Loan
                salary_certificate = input("Do you have a salary certificate? (yes/no): ").lower()
                salary_input = input("Enter your monthly salary: ")

                if salary_input.isdigit():
                    salary = int(salary_input)
                    if salary_certificate == "yes" and salary > 40000:
                        print("You are eligible for a Personal Loan.")
                    else:
                        print("Not eligible: Need salary certificate and salary above 40,000.")
                else:
                    print("Invalid salary input! Please enter numbers only.")

            elif choice == "2":  # Education Loan
                percentage_input = input("Enter your last academic score in whole numbers : ")

                if percentage_input.isdigit():
                    percentage = int(percentage_input)
                    if percentage >= 65:
                        print("You are eligible for an Education Loan.")
                    else:
                        print("Not eligible: Need at least 65% marks.")
                else:
                    print("Invalid percentage input! Please enter numbers only.")

            elif choice == "3":  # Business Loan
                idea = input("Do you have a profitable business idea? (yes/no): ").lower()
                capital_input = input("Enter your available capital in hand: ")

                if capital_input.isdigit():
                    capital = int(capital_input)
                    if idea == "yes" and capital >= 500000:
                        print("You are eligible for a Business Loan.")
                    else:
                        print("Not eligible: Need a profitable idea and at least 5,00,000 capital.")
                else:
                    print("Invalid capital input! Please enter numbers only.")

            else:
                print("Invalid choice! Please select 1, 2, or 3.")

        else:
            print("Alright! You can check loan categories anytime in the future.")

    else:
        print("Invalid input: Please enter a score between 300 and 900.")
