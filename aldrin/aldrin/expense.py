from datetime import datetime

def add_expense(user):
    print("\n-- Add New Expense --")
    category = input("Category (Fuel/Maintenance/Insurance/Other): ")
    amount = float(input("Amount: "))
    date_str = input("Date (YYYY-MM-DD) [leave empty for today]: ")
    description = input("Description: ")

    # Default to today's date if user skips
    if date_str.strip() == "":
        date_str = datetime.today().strftime('%Y-%m-%d')

    try:
        cursor.execute("""
            INSERT INTO expenses (user_id, category, amount, date, description)
            VALUES (%s, %s, %s, %s, %s)
        """, (user['id'], category, amount, date_str, description))
        con.commit()
        print("✅ Expense added successfully!")
    except Exception as e:
        print("❌ Error adding expense:", e)
