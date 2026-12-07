# Expense Tracker (PostgreSQL)

A command-line expense tracking application built with Python and PostgreSQL. It allows users to record, manage, search, and analyse their expenses through a simple interactive menu.

## Features

- Add new expenses.
- View all recorded expenses.
- View an individual expense by ID.
- Update existing expenses.
- Delete expenses.
- Search expenses by category, date, or amount.
- Calculate total spending.
- Calculate total spending by category.
- Validate expense IDs and amounts.
- Store expense records in a PostgreSQL database.

## Technologies Used

- **Python** – application logic and user interaction.
- **PostgreSQL** – relational database for storing expense records.
- **Psycopg** – Python adapter for connecting to PostgreSQL.
- **python-dotenv** – loads database configuration from environment variables.

## Project Structure

expense-tracker-postgresql/
│
├── database.py
├── expenses.py
├── main.py
├── set_up_database.py
├── validation.py
├── requirements.txt
├── .env.example
└── .gitignore


### File Description

- `main.py` – provides the command-line menu and handles user interaction.
- `expenses.py` – contains the functions for creating, retrieving, updating, deleting, and analysing expenses.
- `database.py` – handles the PostgreSQL database connection.
- `set_up_database.py` – creates the expenses table in the database.
- `validation.py` – contains validation functions for expense IDs and amounts.
- `requirements.txt` – lists the Python dependencies.
- `.env.example` – provides a template for the required database environment variables.
- `.gitignore` – specifies files Git should ignore.

## Prerequisites

Before running the application, make sure you have:

- Python installed.
- PostgreSQL installed and running.
- A PostgreSQL database created for the application.

## Installation and Setup

### 1. Clone the repository

git clone https://github.com/DEVMA01/expense-tracker-postgresql.git
```

### 2. Navigate into the project directory

```bash
cd expense-tracker-postgresql
```

### 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with your PostgreSQL connection details:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=expense_tracker
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Make sure the database specified by `DB_NAME` already exists in PostgreSQL.

**Important:** Never upload your `.env` file or expose your database password publicly.

### 6. Create the expenses table

Run:

```bash
python set_up_database.py
```

This creates the `expenses` table in your PostgreSQL database.

### 7. Run the application

```bash
python main.py
```

Follow the interactive menu to manage your expenses.

## Database Structure

The application uses an `expenses` table with the following fields:

| Column | Description |
|---|---|
| `expense_id` | Unique identifier for each expense |
| `description` | Description of the expense |
| `amount` | Expense amount |
| `category` | Expense category |
| `expense_date` | Date and time the expense was recorded |

## Learning Objectives

This project provided practical experience with:

- Connecting Python applications to PostgreSQL.
- Performing CRUD operations (Create, Read, Update, Delete).
- Writing SQL queries from Python.
- Using parameterized queries.
- Organising application logic into separate modules.
- Managing database credentials with environment variables.
- Validating user input.

## Author

**DEVMA01**

GitHub: [https://github.com/DEVMA01](https://github.com/DEVMA01)