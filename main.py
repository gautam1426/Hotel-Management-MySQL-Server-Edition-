from database_handler import DatabaseHandler

def run_system():
    db = DatabaseHandler()
    print("--- WELCOME TO HARSHIL'S HOTEL (SQL Server Edition) ---")

    while True:
        print("\n1. View All Rooms\n2. Book Room\n3. Checkout\n4. Exit")
        choice = input("Enter Choice: ")

        if choice == "1":
            rooms = db.get_all_rooms()
            for r in rooms:
                status = "Booked" if r['is_booked'] else "Available"
                print(f"Room {r['room_number']}: {r['room_type']} - ${r['price']} ({status})")
        
        elif choice == "2":
            name = input("Customer Name: ")
            room_no = int(input("Room Number: "))
            db.book_room(name, room_no)
            print("Room Booked Successfully!")

        elif choice == "3":
            name = input("Customer Name to checkout: ")
            room = db.checkout(name)
            if room:
                print(f"Checked out from Room {room}")
            else:
                print("No booking found.")

        elif choice == "4":
            break

if __name__ == "__main__":
    run_system()