from decimal import Decimal, InvalidOperation


def validate_expense_id(value):
    return value.isdigit() and value != "0"


def validate_amount(amount):
    try:
        value = Decimal(amount)
    except InvalidOperation:
        return False

    return value > 0


def validate_description(description):
    if description is None:
        return False

    description = description.strip()

    if not description:
        return False

    return description


def validate_category(category):
    if category is None:
        return False

    category = category.strip()

    if not category:
        return False

    return category
