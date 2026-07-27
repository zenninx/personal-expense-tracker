import database


def add():

    title = input("Expense name: ")

    amount = float(
        input("Amount: ")
    )

    category = input(
        "Category: "
    )

    date = input(
        "Date (YYYY-MM-DD): "
    )


    database.add_expense(
        title,
        amount,
        category,
        date
    )


    print("Expense added successfully")



def view():

    expenses = database.get_expenses()


    if not expenses:

        print("No expenses found")
        return


    for expense in expenses:

        print("----------------------")
        print("ID:", expense[0])
        print("Title:", expense[1])
        print("Amount: $", expense[2])
        print("Category:", expense[3])
        print("Date:", expense[4])



def delete():

    expense_id = input(
        "Enter expense ID: "
    )


    database.delete_expense(
        expense_id
    )


    print("Expense deleted")



def report():

    total = database.total_expenses()


    print(
        "Total expenses: $",
        total
    )



def menu():

    database.create_table()


    while True:

        print("""
=========================
 PERSONAL EXPENSE TRACKER
=========================

1. Add Expense
2. View Expenses
3. Delete Expense
4. Spending Report
5. Exit

""")


        choice = input(
            "Choose option: "
        )


        if choice == "1":
            add()

        elif choice == "2":
            view()

        elif choice == "3":
            delete()

        elif choice == "4":
            report()

        elif choice == "5":
            break

        else:
            print("Invalid choice")



menu()
