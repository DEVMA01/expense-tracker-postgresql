from database import get_connection


def add_expense(description, amount, category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO expenses(description, amount, category)
    VALUES(%s,%s,%s)""", (description, amount, category
                          ))

    conn.commit()

    cursor.close()
    conn.close()


def get_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ")
    expenses = cursor.fetchall()

    cursor.close()
    conn.close()
    return expenses


def get_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses WHERE expense_id = %s", (expense_id,))
    expense = cursor.fetchone()

    cursor.close()
    conn.close()
    return expense


def update_expense(expense_id, description, amount, category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """UPDATE expenses
           SET description = %s,
           amount = %s,
           category = %s
           WHERE expense_id = %s""", (description, amount, category, expense_id)
    )
    conn.commit()

    cursor.close()
    conn.close()


def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """DELETE FROM expenses
           WHERE expense_id = %s""", (expense_id,)
    )
    conn.commit()

    cursor.close()
    conn.close()


def get_expenses_by_category(category):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses WHERE category = %s", (category,))
    expenses = cursor.fetchall()

    cursor.close()
    conn.close()
    return expenses


def get_expenses_by_date(expense_date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses WHERE expense_date ::DATE = %s",
                   (expense_date,))
    expenses = cursor.fetchall()

    cursor.close()
    conn.close()
    return expenses


def get_expenses_by_amount(amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses WHERE amount = %s",
                   (amount,)
                   )
    expenses = cursor.fetchall()

    cursor.close()
    conn.close()
    return expenses


def get_total_spending():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) AS total_spending FROM expenses ")
    total_spending = cursor.fetchone()

    cursor.close()
    conn.close()
    return total_spending


def calculate_total_spending_by_category():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""SELECT category, SUM(amount) AS total
                  FROM expenses
                  GROUP BY category
                  """)
    total_spending = cursor.fetchall()

    cursor.close()
    conn.close()
    return total_spending
