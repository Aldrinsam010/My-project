import psycopg2
import psycopg2.extras
from psycopg2 import Error
import getpass

con = None

try:
    con = psycopg2.connect(
        host='localhost',
        user='postgres',       # Change if your PostgreSQL user differs
        password='root',       # Change this to your actual pg password
        dbname='vehicle'       # Database name
    )

    if con:
        print("✅ Connected to PostgreSQL database")

except Error as e:
    print(f"Error: {e}")

cursor = con.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

def register():
    print("\n-- Register User --")
    name = input("Name: ")
    email = input("Email: ")
    password = getpass.getpass("Password: ")

    try:
        cursor.execute("""
            INSERT INTO users (name, email, password)
            VALUES (%s, %s, %s)
        """, (name, email, password))
        con.commit()
        print("🎉 Registered successfully!")
    except Exception as e:
        print("Error:", e)
        con.rollback()

def login():
    print("\n-- Login User --")
    email = input("Email: ")
    password = getpass.getpass("Password: ")

    cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
    user = cursor.fetchone()
    if user:
        print("✅ Login successful!")
        from vehicle import vehicle_menu
        vehicle_menu(user)
    else:
        print("❌ Invalid credentials.")

# Run
print("\n1. Register\n2. Login")
ch = input("Enter choice: ")
if ch == "1":
    register()
elif ch == "2":
    login()
else:
    print("Invalid choice")
