def category_summary(expenses):
    summary = {}

    for amount, category, date, desc in expenses:
        amount = float(amount)
        summary[category] = summary.get(category, 0) + amount

    return summary


def total_expense(expenses):
    return sum(float(e[0]) for e in expenses)


def average_expense(expenses):
    return total_expense(expenses) / len(expenses) if expenses else 0
