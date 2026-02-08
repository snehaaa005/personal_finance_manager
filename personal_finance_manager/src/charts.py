import matplotlib.pyplot as plt
from src.reports import category_summary


def show_category_chart(expenses):
    summary = category_summary(expenses)

    if not summary:
        print("No data to display.")
        return

    categories = list(summary.keys())
    amounts = list(summary.values())

    plt.figure()
    plt.bar(categories, amounts)
    plt.title("Category-wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.show()
