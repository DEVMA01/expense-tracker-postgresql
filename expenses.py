
import psycopg
from database import get_connection


def add_expense(description, amount, category):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                """INSERT INTO expenses(description, amount, category)
                VALUES (%s, %s, %s)""",
                (description, amount, category)
            )

        return True

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_expenses():
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute("SELECT * FROM expenses")
            expenses = cursor.fetchall()

        return expenses

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_expense(expense_id):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM expenses WHERE expense_id = %s",
                (expense_id,)
            )
            expense = cursor.fetchone()

        return expense

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def update_expense(expense_id, description, amount, category):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                """UPDATE expenses
                SET description = %s,
                    amount = %s,
                    category = %s
                WHERE expense_id = %s""",
                (description, amount, category, expense_id)
            )

            updated = cursor.rowcount > 0

        return updated

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def delete_expense(expense_id):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                """DELETE FROM expenses
                WHERE expense_id = %s""",
                (expense_id,)
            )

            deleted = cursor.rowcount > 0

        return deleted

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_expenses_by_category(category):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM expenses WHERE category = %s",
                (category,)
            )
            expenses = cursor.fetchall()

        return expenses

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_expenses_by_date(expense_date):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM expenses WHERE expense_date::DATE = %s",
                (expense_date,)
            )
            expenses = cursor.fetchall()

        return expenses

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_expenses_by_amount(amount):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM expenses WHERE amount = %s",
                (amount,)
            )
            expenses = cursor.fetchall()

        return expenses

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def get_total_spending():
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT SUM(amount) AS total_spending FROM expenses"
            )
            total_spending = cursor.fetchone()

        return total_spending

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False


def calculate_total_spending_by_category():
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                """SELECT category, SUM(amount) AS total
                FROM expenses
                GROUP BY category"""
            )
            total_spending = cursor.fetchall()

        return total_spending

    except psycopg.Error as error:
        print(f"Database error: {error}")
        return False
