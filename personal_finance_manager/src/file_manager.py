import csv
import os

FILE_PATH = "data/expenses.csv"
BACKUP_PATH = "data/backup_expenses.csv"


def save_expense(expense):
    os.makedirs("data", exist_ok=True)
    with open(FILE_PATH, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(expense.to_list())


def load_expenses():
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as file:
        return list(csv.reader(file))


def backup_data():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as src, open(BACKUP_PATH, "w", newline="") as dst:
            dst.write(src.read())


def restore_data():
    if os.path.exists(BACKUP_PATH):
        with open(BACKUP_PATH, "r") as src, open(FILE_PATH, "w", newline="") as dst:
            dst.write(src.read())
