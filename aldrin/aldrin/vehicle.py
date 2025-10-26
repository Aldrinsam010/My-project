import psycopg2
import psycopg2.extras
from psycopg2 import Error
from datetime import datetime, timedelta

# ---------- DB CONNECTION ----------
con = None
try:
    con = psycopg2.connect(
        host='localhost',
        user='postgres',       # Change if your PostgreSQL user differs
        password='root',       # Change this to your actual pg password
        dbname='vehicle'
    )
    if con:
        print("✅ Connected to PostgreSQL database")
except Error as e:
    print(f"Error: {e}")

cursor = con.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

# ---------- ADD EXPENSE ----------
def add_expense(user):
    print("\n-- Add New Expense --")
    vehicle_type = input("Vehicle (Car/Bike): ")
    category = input("Category (Fuel/Maintenance/Insurance/Other): ")
    amount = float(input("Amount: "))
    date_str = input("Date (YYYY-MM-DD) [leave empty for today]: ")
    description = input("Description: ")

    if date_str.strip() == "":
        date_str = datetime.today().strftime('%Y-%m-%d')

    try:
        cursor.execute("""
            INSERT INTO expenses (user_id, vehicle_type, category, amount, date, description)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (user['user_id'], vehicle_type, category, amount, date_str, description))
        con.commit()
        print(f"✅ Expense added successfully for {vehicle_type}!")
    except Exception as e:
        print("❌ Error adding expense:", e)
        con.rollback()

# ---------- EXPENSE REPORT ----------
def expense_report(user):
    while True:
        print("\n-- Expense Report --")
        print("1. View All Expenses")
        print("2. View Expenses by Category")
        print("3. Monthly Summary")
        print("4. Vehicle-wise Report")
        print("5. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            cursor.execute("SELECT * FROM expenses WHERE user_id=%s", (user['user_id'],))
            for e in cursor.fetchall():
                print(f"[{e['vehicle_type']}] {e['category']} - ₹{e['amount']} on {e['date']} ({e['description']})")

        elif choice == "2":
            cat = input("Enter category: ")
            cursor.execute("SELECT * FROM expenses WHERE user_id=%s AND category=%s", (user['user_id'], cat))
            for e in cursor.fetchall():
                print(f"[{e['vehicle_type']}] {e['category']} - ₹{e['amount']} on {e['date']}")

        elif choice == "3":
            cursor.execute("""
                SELECT vehicle_type, TO_CHAR(date, 'YYYY-MM') as month, SUM(amount) as total
                FROM expenses WHERE user_id=%s
                GROUP BY vehicle_type, month
            """, (user['user_id'],))
            for e in cursor.fetchall():
                print(f"{e['month']} | {e['vehicle_type']} | Total: ₹{e['total']}")

        elif choice == "4":
            vtype = input("Enter Vehicle (Car/Bike): ")
            cursor.execute("SELECT * FROM expenses WHERE user_id=%s AND vehicle_type=%s", (user['user_id'], vtype))
            for e in cursor.fetchall():
                print(f"{e['category']} - ₹{e['amount']} on {e['date']} ({e['description']})")

        elif choice == "5":
            break
        else:
            print("Invalid choice!")

# ---------- REMINDERS ----------
def add_reminder(user):
    print("\n-- Add Reminder --")
    vehicle_type = input("Vehicle (Car/Bike): ")
    title = input("Reminder Title (e.g., Insurance Renewal, Service): ")
    due_date = input("Due Date (YYYY-MM-DD): ")

    try:
        cursor.execute("""
            INSERT INTO reminders (user_id, vehicle_type, title, due_date)
            VALUES (%s, %s, %s, %s)
        """, (user['user_id'], vehicle_type, title, due_date))
        con.commit()
        print("✅ Reminder added successfully!")
    except Exception as e:
        print("❌ Error adding reminder:", e)
        con.rollback()

def check_reminders(user):
    today = datetime.today().strftime('%Y-%m-%d')
    upcoming = (datetime.today() + timedelta(days=7)).strftime('%Y-%m-%d')

    cursor.execute("""
        SELECT * FROM reminders
        WHERE user_id=%s AND due_date BETWEEN %s AND %s AND status='Pending'
    """, (user['user_id'], today, upcoming))

    reminders = cursor.fetchall()
    if reminders:
        print("\n🔔 Upcoming Reminders:")
        for r in reminders:
            print(f"- {r['title']} for {r['vehicle_type']} due on {r['due_date']}")
    else:
        print("\n✅ No upcoming reminders this week!")

def mark_reminder_done(user):
    reminder_id = input("Enter Reminder ID to mark as done: ")
    cursor.execute("UPDATE reminders SET status='Done' WHERE reminder_id=%s AND user_id=%s",
                   (reminder_id, user['user_id']))
    con.commit()
    print("✅ Reminder marked as done!")

# ---------- VEHICLE MENU ----------
def vehicle_menu(user):
    check_reminders(user)  # 🔔 Auto show reminders when login

    while True:
        print("\n-- Vehicle Expense Manager --")
        print("1. Add Expense")
        print("2. Expense Reports")
        print("3. Add Reminder")
        print("4. Mark Reminder as Done")
        print("5. Logout")
        choice = input("Enter choice: ")

        if choice == "1":
            add_expense(user)
        elif choice == "2":
            expense_report(user)
        elif choice == "3":
            add_reminder(user)
        elif choice == "4":
            mark_reminder_done(user)
        elif choice == "5":
            print("👋 Logged out!")
            break
        else:
            print("Invalid choice!")
