name = input("What is your name? ")
print("Hello, " + name + " you are welcome to Chikemka's Expense Tracker")
expenses = [
    {"category": "Food", "amount": 2000},
    {"category": "Transportation", "amount": 5000},
    {"category": "Miscellaneous", "amount": 3000},
    {"category": "Utility", "amount": 7000},
    {"category": "Clothing", "amount": 4000},
    {"category": "Savings", "amount": 10000},
]

while True:
    print("\nMenu:")
    print("1: Add Expenses")
    print("2: View Expenses")
    print("3: Show Total")
    print("4: Highest Expenses")
    print("5: Exit")
    choice = input("What is your choice? ")

    if choice == "1":
        category = input("Enter category: ")
        try:
            amount = float(input("Enter amount: "))
            expenses.append({"category": category, "amount": amount})
            print("Expense added successfully!")
        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "2":
        if not expenses:
            print("No expenses yet.")
        else:
            print("Your Expenses:")
            for exp in expenses:
                print(f"{exp['category']} - {exp['amount']}")

    elif choice == "3":
        if not expenses:
            print("No expenses to calculate")
        else:
            total = sum(exp["amount"] for exp in expenses)
            print(f"Total Expenses: {total}")

    elif choice == "4":
        if not expenses:
            print("No expenses to check")
        else:
            highest = max(expenses, key=lambda x: x["amount"])
            print(f"Highest Expense: {highest['category']} - {highest['amount']}")

    elif choice == "5":
        print("Thank you for using Chikemka's Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please select a valid option.")