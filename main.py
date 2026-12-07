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


def display_expenses():
    expenses = get_expenses()
    print(f"{'=' * 20} ALL EXPENSES {'=' * 20}")
    print(
        f"{'ID':<5}{'DESCRIPTION':<20}{'AMOUNT':<15}{'CATEGORY':<20}{'DATE AND TIME'}")
    for expense in expenses:
        print(
            f"{expense[0]:<5}{expense[1]:<20}{expense[2]:<15}{expense[3]:<20}{expense[4].date()}"
        )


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

        description = input("Enter the expense description : ")
        while True:
            amount = input("Enter amount of expense : ")
            validate = validate_amount(amount)
            if not validate:
                print("Enter a correct amount ")
                continue

            category = input("Enter expense category : ")

            add_expense(description, amount, category)

            print("Expense successfully added")
            break

    elif choice == "2":
        display_expenses()
    elif choice == "3":
        display_expenses()

        while True:
            by_id = input("Enter expense id : ")
            validate = validate_expense_id(by_id)
            if not validate:
                print("Enter a correct ID ")
                continue

            expense = get_expense(by_id)

            if expense is None:
                print("Expense not found")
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

            if expense is None:
                print("Expense not found")
                continue

            print(f"""{'\nCurrent Details'}
            
        {'ID':<15}: {expense[0]}
        {'DESCRIPTION':<15}: {expense[1]}
        {'AMOUNT':<15}: {expense[2]}
        {'CATEGORY':<15}: {expense[3]}
        """)
            new_description = input(
                "Enter new description (press Enter to keep current):")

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

                amount = new_amount
                break

            new_category = input(
                "Enter new category (press Enter to keep current): ")

            if new_description == "":
                description = expense[1]
            else:
                description = new_description
            if new_category == "":
                category = expense[3]
            else:
                category = new_category

            update_expense(expense_id, description, amount, category)
            print("Expense updated")
            break

    elif choice == "5":
        display_expenses()

        expense_id = input("\n Enter expense ID to delete : ")
        delete_expense(expense_id)

        print("Expense deleted")
    elif choice == "6":
        category = input("Enter expense category: ").title()

        expenses = (category)
        print(f"EXPENSES UNDER THE {category.upper()} CATEGORY")
        print(
            f"{'ID':<5}{'DESCRIPTION':<20}{'AMOUNT':<15}{'CATEGORY':<20}{'DATE AND TIME'}")
        for expense in expenses:
            print(
                f"{expense[0]:<5}{expense[1]:<20}{expense[2]:<15}{expense[3]:<20}{expense[4].date()}"
            )

    elif choice == "7":
        expense_date = input("Enter expense date (YYYY-MM-DD): ")

        expenses = get_expenses_by_date(expense_date)
        print(f"EXPENSES ON  {expense_date} ")
        print(
            f"{'ID':<5}{'DESCRIPTION':<20}{'AMOUNT':<15}{'CATEGORY':<20}{'DATE AND TIME'}")
        for expense in expenses:
            print(
                f"{expense[0]:<5}{expense[1]:<20}{expense[2]:<15}{expense[3]:<20}{expense[4].date()}"
            )
    elif choice == "8":
        expense_amount = input("Enter expense amount: ")

        expenses = get_expenses_by_amount(expense_amount)
        print(f"EXPENSES OF {expense_amount} ")
        print(
            f"{'ID':<5}{'DESCRIPTION':<20}{'AMOUNT':<15}{'CATEGORY':<20}{'DATE AND TIME'}")
        for expense in expenses:
            print(
                f"{expense[0]:<5}{expense[1]:<20}{expense[2]:<15}{expense[3]:<20}{expense[4].date()}"
            )

    elif choice == "9":
        total_spending = get_total_spending()

        print(f"{'TOTAL SPENDING IS ':<5}{total_spending[0]}")
    elif choice == "10":
        total_spending = calculate_total_spending_by_category()
        print(
            f"{'CATEGORY':<15}{'TOTAL'}")
        for category in total_spending:
            print(
                f"{category[0]:<15}{category[1]}"
            )
    else:
        print("Choose between 0-10")
