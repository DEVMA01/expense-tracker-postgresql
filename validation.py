def validate_expense_id(value):
    return value.isdigit() and value != "0"


def validate_amount(amount):
    try:
        value = float(amount)
    except ValueError:
        return False

    return value > 0
