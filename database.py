import sqlite3


DATABASE = "expenses.db"


def connect():

    return sqlite3.connect(DATABASE)



def create_table():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        amount REAL,
        category TEXT,
        date TEXT

    )
    """)

    conn.commit()

    conn.close()



def add_expense(title, amount, category, date):

    conn = connect()

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO expenses(title, amount, category, date)
        VALUES(?,?,?,?)
        """,
        (title, amount, category, date)
    )


    conn.commit()
    conn.close()



def get_expenses():

    conn = connect()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM expenses"
    )

    expenses = cursor.fetchall()


    conn.close()

    return expenses



def delete_expense(expense_id):

    conn = connect()

    cursor = conn.cursor()


    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )


    conn.commit()

    conn.close()



def total_expenses():

    conn = connect()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT SUM(amount) FROM expenses"
    )


    total = cursor.fetchone()[0]


    conn.close()


    return total if total else 0
