import mysql.connector

class DatabaseHandler:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",         # Verify your MySQL username
                password="14261426", # Verify your MySQL password
                database="hotel_db"
            )
            self.cursor = self.connection.cursor(dictionary=True)
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            exit()

    def get_all_rooms(self):
        self.cursor.execute("SELECT * FROM rooms")
        return self.cursor.fetchall()

    def get_available_rooms(self):
        self.cursor.execute("SELECT * FROM rooms WHERE is_booked = FALSE")
        return self.cursor.fetchall()

    def book_room(self, customer_name, room_number):
        """
        Fixes the AttributeError by providing the exact method name 
        called in main.py
        """
        # Check if room exists and is not booked
        self.cursor.execute("SELECT is_booked FROM rooms WHERE room_number = %s", (room_number,))
        room = self.cursor.fetchone()
        
        if not room:
            print(f"Room {room_number} does not exist.")
            return False
        if room['is_booked']:
            print(f"Room {room_number} is already booked.")
            return False

        # Perform the booking
        self.cursor.execute("UPDATE rooms SET is_booked = TRUE WHERE room_number = %s", (room_number,))
        self.cursor.execute("INSERT INTO bookings (customer_name, room_number) VALUES (%s, %s)", 
                           (customer_name, room_number))
        self.connection.commit()
        print(f"Room {room_number} successfully booked for {customer_name}!")
        return True

    def checkout_room(self, customer_name):
        # Find the booking first
        self.cursor.execute("SELECT room_number FROM bookings WHERE customer_name = %s", (customer_name,))
        result = self.cursor.fetchone()
        
        if result:
            room_no = result['room_number']
            self.cursor.execute("UPDATE rooms SET is_booked = FALSE WHERE room_number = %s", (room_no,))
            self.cursor.execute("DELETE FROM bookings WHERE customer_name = %s", (customer_name,))
            self.connection.commit()
            print(f"Customer {customer_name} checked out from room {room_no}.")
            return True
        print(f"No booking found for {customer_name}.")
        return False
    def checkout(self, customer_name):
        """Removes the booking and frees the room in the database."""
        # 1. Find the room number associated with this customer
        self.cursor.execute("SELECT room_number FROM bookings WHERE customer_name = %s", (customer_name,))
        result = self.cursor.fetchone()
        
        if result:
            room_no = result['room_number']
            # 2. Update room status to available (FALSE)
            self.cursor.execute("UPDATE rooms SET is_booked = FALSE WHERE room_number = %s", (room_no,))
            # 3. Delete the booking record
            self.cursor.execute("DELETE FROM bookings WHERE customer_name = %s", (customer_name,))
            
            self.connection.commit()
            return room_no # Return the room number so main.py can print it
        
        return None # Return None if no booking was found