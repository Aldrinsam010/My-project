from datetime import datetime, timedelta

def service_reminder(user):
    print("\n-- Service Reminder --")
    choice = input("1. Add/Update Reminder\n2. View Reminder\nEnter choice: ")

    if choice == '1':
        last_service = input("Last Service Date (YYYY-MM-DD): ")
        gap_days = int(input("Service Interval (days): "))
        notes = input("Notes: ")

        
        last_service_date = datetime.strptime(last_service, '%Y-%m-%d').date()
        next_service_date = last_service_date + timedelta(days=gap_days)

        cursor.execute("SELECT * FROM service_reminders WHERE user_id=%s", (user['user_id'],))
        if cursor.fetchone():
            cursor.execute("""
                UPDATE service_reminders 
                SET last_service_date=%s, next_service_date=%s, notes=%s
                WHERE user_id=%s
            """, (last_service_date, next_service_date, notes, user['user_id']))
        else:
            cursor.execute("""
                INSERT INTO service_reminders (user_id, last_service_date, next_service_date, notes)
                VALUES (%s, %s, %s, %s)
            """, (user['id'], last_service_date, next_service_date, notes))
        con.commit()
        print("✅ Reminder saved!")

    elif choice == '2':
        cursor.execute("SELECT * FROM service_reminders WHERE user_id=%s", (user['user_id'],))
        reminder = cursor.fetchone()
        if reminder:
            print(f"\nLast Service: {reminder['last_service_date']}")
            print(f"Next Service: {reminder['next_service_date']}")
            print(f"Notes: {reminder['notes']}")
            
            
            today = datetime.today().date()
            if today >= reminder['next_service_date']:
                print("⚠️ Service is due! Please schedule soon.")
            else:
                days_left = (reminder['next_service_date'] - today).days
                print(f"✅ {days_left} days left for next service.")
        else:
            print("No reminder found. Please add one first.")
    else:
        print("Invalid choice")
