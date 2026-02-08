from src.expense import Expense
from src.file_manager import *
from src.utils import *
from src.reports import *
from src.charts import show_category_chart


def add_expense():
    amount = input("Enter amount: ")
    if not valid_amount(amount):
        print("Invalid amount!")
        return

    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")
    if not valid_date(date):
        print("Invalid date!")
        return

    desc = input("Enter description: ")

    save_expense(Expense(amount, category, date, desc))
    print("✅ Expense added successfully!")


def view_expenses():
    for e in load_expenses():
        print(e)


def show_reports():
    expenses = load_expenses()
    print("Total:", total_expense(expenses))
    print("Average:", average_expense(expenses))
    print("Category Summary:", category_summary(expenses))


def show_chart():
    show_category_chart(load_expenses())
