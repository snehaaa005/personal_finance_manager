from datetime import datetime


def valid_amount(amount):
    try:
        return float(amount) > 0
    except:
        return False


def valid_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except:
        return False
