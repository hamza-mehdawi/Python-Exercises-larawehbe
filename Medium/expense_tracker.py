"""Expense Tracker CLI"""

import os
import pandas as pd
from datetime import date, datetime

FILE = "expenses.csv"


class Expense:
    def __init__(self, category, amount, expense_date, note=""):
        self.category = category
        self.amount = float(amount)
        self.date = expense_date
        self.note = note


class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(
        self,
        category: str,
        amount: float,
        expense_date: str,
        note: str = "",
    ):
        parsed_date = None

        for date_format in ("%Y-%m-%d", "%Y/%m/%d"):
            try:
                parsed_date = datetime.strptime(expense_date, date_format).date()
                break
            except ValueError:
                continue

        if parsed_date is None:
            raise ValueError(
                f"Invalid date '{expense_date}'. Use YYYY-MM-DD or YYYY/MM/DD."
            )

        item = Expense(category, amount, parsed_date.isoformat(), note)
        self.expenses.append(item)
        return item

    def view_expenses(self):
        if not self.expenses:
            print("No expenses yet.")
            return

        for i, e in enumerate(self.expenses, 1):
            print(f"{i}. {e.date} | {e.category} | {e.amount:.2f} | {e.note}")

    def category_summary(self):
        totals = {}

        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount

        for category, total in totals.items():
            print(f"{category}: {total:.2f}")

        return totals

    def save_to_csv(self, path=FILE):
        pd.DataFrame([vars(e) for e in self.expenses]).to_csv(path, index=False)
        print(f"Saved {len(self.expenses)} expenses to {path}")

    def load_from_csv(self, path=FILE):
        if not os.path.exists(path):
            print("No saved file found.")
            return

        df = pd.read_csv(path)
        self.expenses = [
            Expense(
                row.category,
                row.amount,
                row.date,
                getattr(row, "note", ""),
            )
            for row in df.itertuples(index=False)
        ]
        print(f"Loaded {len(self.expenses)} expenses from {path}")


def main():
    manager = ExpenseManager()

    while True:
        choice = input(
            "\n1) Add  2) View  3) Summary  4) Save  5) Load  6) Exit\nChoice: "
        ).strip()

        if choice == "1":
            category = input("Category: ").strip()

            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Amount must be a number.")
                continue

            expense_date = (
                input("Date (YYYY-MM-DD or YYYY/MM/DD, empty = today): ").strip()
                or date.today().isoformat()
            )
            note = input("Note (optional): ").strip()

            try:
                manager.add_expense(category, amount, expense_date, note)
            except ValueError as exc:
                print(exc)

        elif choice == "2":
            manager.view_expenses()

        elif choice == "3":
            manager.category_summary()

        elif choice == "4":
            manager.save_to_csv()

        elif choice == "5":
            manager.load_from_csv()

        elif choice == "6":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()