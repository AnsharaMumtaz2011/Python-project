def add_income(income_list):
    amount = int(input("Enter income amount: "))
    income_list.append({"amount": amount})
    print("Income added!")

def add_expense(expenses_list):
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")
    expenses_list.append({"amount": amount, "category": category})
    print("Expense added!")

def show_balance(income, expenses):
    total_income = sum(i["amount"] for i in income)
    total_expenses = sum(e["amount"] for e in expenses)
    print(f"Total Income: {total_income}")
    print(f"Total Expenses: {total_expenses}")
    print(f"Balance: {total_income - total_expenses}")

def main():
    income = []
    expenses = []
    while True:
        print("\n1. Add Income")
        print("2. Add Expense")
        print("3. Check Balance")
        print("4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_income(income)
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            show_balance(income, expenses)
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

main()