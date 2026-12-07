from database import get_connection


connection = get_connection()
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        expense_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        description VARCHAR(150) NOT NULL,
        amount NUMERIC(12, 2) NOT NULL,
        category VARCHAR(50) NOT NULL,
        expense_date TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
""")

connection.commit()

print("Expenses table created successfully!")

cursor.close()
connection.close()
