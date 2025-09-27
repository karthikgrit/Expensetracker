import csv

expenses = []
monthly_budget = 0

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please try again.")
        return
    description = input("Enter description: ")
    expense = {'date': date, 'category': category, 'amount': amount, 'description': description}
    expenses.append(expense)
    print("Expense added successfully.")

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nAll Expenses:")
    for exp in expenses:
        if all(k in exp and exp[k] for k in ['date', 'category', 'amount', 'description']):
            print(f"{exp['date']} | {exp['category']} | {exp['amount']} | {exp['description']}")
        else:
            print("Incomplete expense entry encountered, skipping.")

def set_budget():
    global monthly_budget
    try:
        monthly_budget = float(input("Enter your monthly budget: "))
        print(f"Monthly budget set to {monthly_budget}")
    except ValueError:
        print("Invalid value. Budget not set.")

def track_budget():
    total = sum(exp['amount'] for exp in expenses if 'amount' in exp)
    print(f"Total expenses so far: {total}")
    if monthly_budget == 0:
        print("No monthly budget set yet. Please set it first.")
        return
    if total > monthly_budget:
        print(f"Warning: You have exceeded your budget by {total - monthly_budget}")
    else:
        print(f"You have {monthly_budget - total} left for the month.")

def save_expenses(filename='expenses.csv'):
    try:
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['date', 'category', 'amount', 'description']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(expenses)
        print("Expenses saved to file.")
    except Exception as e:
        print(f"Error saving file: {e}")

def load_expenses(filename='expenses.csv'):
    try:
        with open(filename, 'r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            expenses.clear()
            for row in reader:
                if all(k in row and row[k] for k in ['date', 'category', 'amount', 'description']):
                    try:
                        row['amount'] = float(row['amount'])
                        expenses.append(row)
                    except ValueError:
                        continue
        print("Expenses loaded from file.")
    except FileNotFoundError:
        print("No previous expense file found. Starting fresh.")
    except Exception as e:
        print(f"Error loading file: {e}")

def menu():
    load_expenses()
    while True:
        print("""
        Personal Expense Tracker
        1. Add expense
        2. View expenses
        3. Track budget
        4. Save expenses
        5. Exit
        """)
        choice = input("Choose an option: ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            set_budget()
            track_budget()
        elif choice == '4':
            save_expenses()
        elif choice == '5':
            save_expenses()
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
