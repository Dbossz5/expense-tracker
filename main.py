import csv
import os
import sys
from datetime import date

# Make sure the ₦ sign prints correctly in the Windows terminal
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Transport", "Data/Airtime", "School", "Bills", "Other"]


def load_expenses():
    """Read all expenses from the CSV file."""
    if not os.path.exists(FILE_NAME):
        return []
    expenses = []
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                row["amount"] = float(row["amount"])
                expenses.append(row)
            except (KeyError, ValueError):
                continue  # skip broken rows instead of crashing
    return expenses


def save_expense(expense):
    """Add one expense to the end of the CSV file."""
    file_exists = os.path.exists(FILE_NAME)
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)


def choose_category():
    print()
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")
    while True:
        choice = input("Choose a category: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print(f"Please enter a number from 1 to {len(CATEGORIES)}.")


def ask_amount():
    while True:
        try:
            amount = float(input("Amount (₦): ").replace(",", ""))
            if amount <= 0:
                print("Amount must be more than 0.")
                continue
            return amount
        except ValueError:
            print("Please enter a number, like 1500 or 250.50")


def add_expense(expenses):
    category = choose_category()
    description = input("Description: ").strip() or "-"
    amount = ask_amount()

    expense = {
        "date": date.today().isoformat(),
        "category": category,
        "description": description,
        "amount": amount,
    }
    save_expense(expense)
    expenses.append(expense)
    print(f"\nAdded ₦{amount:,.2f} for {category}.")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses yet. Choose 1 to add one.")
        return
    print(f"\n{'Date':<12}{'Category':<14}{'Amount':>14}  Description")
    print("-" * 60)
    for e in expenses:
        amount = "₦" + format(e["amount"], ",.2f")
        print(f"{e['date']:<12}{e['category']:<14}{amount:>14}  {e['description']}")


def show_summary(expenses):
    if not expenses:
        print("\nNo expenses yet. Choose 1 to add one.")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    grand_total = sum(totals.values())
    print("\nSpending by category:")
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        percent = total / grand_total * 100
        print(f"{category:<14}₦{total:>13,.2f}  ({percent:.0f}%)")
    print("-" * 38)
    print(f"{'Total':<14}₦{grand_total:>13,.2f}")


def show_month_total(expenses):
    this_month = date.today().strftime("%Y-%m")
    total = sum(e["amount"] for e in expenses if e["date"].startswith(this_month))
    print(f"\nTotal spent this month ({this_month}): ₦{total:,.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("""
--- Expense Tracker ---
1. Add expense
2. View all expenses
3. Summary by category
4. This month's total
5. Quit""")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            show_month_total(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("\nInvalid option, choose 1-5.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()