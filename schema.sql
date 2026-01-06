CREATE DATABASE IF NOT EXISTS hotel_db;
USE hotel_db;

CREATE TABLE rooms (
    room_number INT PRIMARY KEY,
    room_type VARCHAR(50) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    is_booked BOOLEAN DEFAULT FALSE
);

CREATE TABLE bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    room_number INT,
    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (room_number) REFERENCES rooms(room_number)
);

-- Insert initial sample data
INSERT INTO rooms (room_number, room_type, price) VALUES 
(101, 'Standard Single', 99.00),
(102, 'Standard Double', 149.00),
(201, 'Deluxe Suite', 249.00),
(202, 'Executive Suite', 349.00);
INSERT INTO rooms (room_number, room_type, price) VALUES 
(301, 'Presidential Suite', 499.00);
(302, 'Family Room', 199.00);
(303, 'Honeymoon Suite', 399.00);
(304, 'Accessible Room', 129.00);
(305, 'Penthouse Suite', 599.00);
