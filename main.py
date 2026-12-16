from expenses import add_expense
from expenses import get_expenses
from expenses import get_expense
from expenses import update_expense
from expenses import delete_expense
from expenses import get_expenses_by_category
from expenses import get_expenses_by_date
from expenses import get_expenses_by_amount
from expenses import get_total_spending
from expenses import calculate_total_spending_by_category
from validation import validate_expense_id
from validation import validate_amount
from decimal import Decimal
from validation import validate_description
from validation import validate_category
from validation import validate_date


def display_expense_records(expenses):
    print(
        f"{'ID':<5}{'DESCRIPTION':<20}{'AMOUNT':<15}{'CATEGORY':<20}{'DATE AND TIME'}"
    )

    for expense in expenses:
        print(
            f"{expense[0]:<5}{expense[1]:<20}{expense[2]:<15}{expense[3]:<20}{expense[4].date()}"
        )


def display_expenses():
    expenses = get_expenses()

    if expenses is False:
        print("Unable to retrieve expenses.")
        return

    if not expenses:
        print("No expenses found.")
        return

    print(f"{'=' * 20} ALL EXPENSES {'=' * 20}")
    display_expense_records(expenses)


while True:
    print("""
    ========================
        EXPENSE TRACKER
    ========================

    1. Add expense
    2. View all expenses
    3. View one expense
    4. Update expense
    5. Delete expense
    6. Search by category
    7. Search by date
    8. Search by amount
    9. Total spending
    10. Spending by category
    0. Exit
    """)

    choice = input("Enter a choice : ")

    if choice == "0":
        print("GOODBYE!!")
        break
    elif choice == "1":
        while True:
            description = input("Enter the expense description : ")

            validate = validate_description(description)

            if not validate:
                print("Enter a correct description")
                continue

            description = validate
            break
        while True:
            amount = input(
                "Enter amount : "
            )

            validate = validate_amount(amount)

            if not validate:
                print("Enter a correct amount")
                continue

            amount = Decimal(amount)

            break

        while True:
            category = input("Enter the expense category : ")

            validate = validate_category(category)

            if not validate:
                print("Enter a correct category")
                continue

            category = validate
            break

        success = add_expense(description, amount, category)

        if success:
            print("Expense successfully added.")
        else:
            print("Could not add expense.")

    elif choice == "2":
        display_expenses()
    elif choice == "3":
        display_expenses()

        while True:
            by_id = input("Enter expense id: ")
            validate = validate_expense_id(by_id)

            if not validate:
                print("Enter a correct ID.")
                continue

            expense = get_expense(by_id)

            if expense is False:
                print("Unable to retrieve expense.")
                break

            if expense is None:
                print("Expense not found.")
                continue

            print(f"""{'\nExpense Details'}
            {'-' * 15}
            {'ID':<15}: {expense[0]}
            {'DESCRIPTION':<15}: {expense[1]}
            {'AMOUNT':<15}: {expense[2]}
            {'CATEGORY':<15}: {expense[3]}
            {'DATE':<15}: {expense[4].date()}""")
            break
    elif choice == "4":

        display_expenses()

        while True:
            expense_id = input("\nEnter expense ID to update: ")
            validate = validate_expense_id(expense_id)
            if not validate:
                print("Enter a correct ID ")
                continue

            expense = get_expense(expense_id)

            if expense is False:
                print("Unable to retrieve expense.")
                break

            if expense is None:
                print("Expense not found.")
                continue
            print(f"""{'\nCurrent Details'}
            
        {'ID':<15}: {expense[0]}
        {'DESCRIPTION':<15}: {expense[1]}
        {'AMOUNT':<15}: {expense[2]}
        {'CATEGORY':<15}: {expense[3]}
        """)
            while True:

                new_description = input(
                    "Enter new description (Press enter to keep current):")
                if new_description == "":
                    description = expense[1]
                    break

                validate = validate_description(new_description)

                if not validate:
                    print("Enter a new description")
                    continue

                description = validate
                break

            while True:
                new_amount = input(
                    "Enter new amount (press Enter to keep current): "
                )

                if new_amount == "":
                    amount = expense[2]
                    break

                validate = validate_amount(new_amount)

                if not validate:
                    print("Enter a correct amount")
                    continue

                amount = Decimal(new_amount)
                break

            while True:

                new_category = input(
                    "Enter new category (Press enter to keep current):")
                if new_category == "":
                    category = expense[3]
                    break

                validate = validate_category(new_category)

                if not validate:
                    print("Enter a new category")
                    continue

                category = validate
                break

            success = update_expense(expense_id, description, amount, category)

            if success:
                print("Expense updated successfully.")
            else:
                print("Could not update expense.")

            break

    elif choice == "5":
        display_expenses()

        while True:
            expense_id = input("\nEnter expense ID to delete: ")

            validate = validate_expense_id(expense_id)

            if not validate:
                print("Enter a correct ID.")
                continue

            expense = get_expense(expense_id)

            if expense is False:
                print("Unable to retrieve expense.")
                break

            if expense is None:
                print("Expense not found.")
                continue

            success = delete_expense(expense_id)

            if success:
                print("Expense deleted successfully.")
            else:
                print("Could not delete expense.")

            break
    elif choice == "6":
        category = input("Enter expense category: ").title()

        expenses = get_expenses_by_category(category)

        if expenses is False:
            print("Unable to retrieve expenses.")
        elif not expenses:
            print("No matching expenses found.")
        else:
            print(f"EXPENSES UNDER THE {category.upper()} CATEGORY")
            display_expense_records(expenses)

    elif choice == "7":
        while True:
            expense_date = input("Enter expense date (YYYY-MM-DD): ")

            validate = validate_date(expense_date)

            if not validate:
                print("Enter a valid date (YYYY-MM-DD).")
                continue

            expense_date = validate
            break

        expenses = get_expenses_by_date(expense_date)

        if expenses is False:
            print("Unable to retrieve expenses.")

        elif not expenses:
            print("No matching expenses found.")

        else:
            print(f"EXPENSES ON {expense_date}")
            display_expense_records(expenses)

    elif choice == "8":
        while True:
            expense_amount = input("Enter expense amount: ")

            validate = validate_amount(expense_amount)

            if not validate:
                print("Enter a correct amount.")
                continue

            expense_amount = Decimal(expense_amount)
            break

        expenses = get_expenses_by_amount(expense_amount)

        if expenses is False:
            print("Unable to retrieve expenses.")

        elif not expenses:
            print("No matching expenses found.")

        else:
            print(f"EXPENSES OF ₦{expense_amount}")
            display_expense_records(expenses)
    elif choice == "9":
        total_spending = get_total_spending()

        if total_spending is False:
            print("Unable to retrieve total spending.")

        else:
            total = total_spending[0] or 0
            print(f"{'TOTAL SPENDING IS ':<5}₦{total}")
    elif choice == "10":
        total_spending = calculate_total_spending_by_category()

        if total_spending is False:
            print("Unable to retrieve spending by category.")

        elif not total_spending:
            print("No expenses found.")

        else:
            print(f"{'CATEGORY':<20}{'TOTAL SPENDING'}")

            for category in total_spending:
                print(f"{category[0]:<20}₦{category[1]}")
    else:
        print("Choose between 0-10")
