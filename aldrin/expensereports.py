def expense_report(user):
    print("\n-- Expense Report --")
    print("1. View All Expenses")
    print("2. View Expenses by Category")
    print("3. Monthly Summary")
    choice = input("Enter choice: ")

    if choice == '1':
        cursor.execute("SELECT * FROM expenses WHERE user_id=%s ORDER BY date DESC", (user['id'],))
        rows = cursor.fetchall()
        for row in rows:
            print(f"{row['date']} | {row['category']} | ₹{row['amount']} | {row['description']}")
        print("---- End of Report ----")

    elif choice == '2':
        cat = input("Enter category: ")
        cursor.execute("SELECT * FROM expenses WHERE user_id=%s AND category=%s ORDER BY date DESC", (user['user_id'], cat))
        rows = cursor.fetchall()
        for row in rows:
            print(f"{row['date']} | ₹{row['amount']} | {row['description']}")
        print("---- End of Report ----")

    elif choice == '3':
        cursor.execute("""
            SELECT DATE_FORMAT(date, '%Y-%m') as month, SUM(amount) as total 
            FROM expenses 
            WHERE user_id=%s 
            GROUP BY month
            ORDER BY month DESC
        """, (user['user_id'],))
        rows = cursor.fetchall()
        for row in rows:
            print(f"{row['month']} | Total: ₹{row['total']}")
        print("---- End of Report ----")

    else:
        print("Invalid choice")
