# Hotel Management System

## Overview
A Python-based hotel room booking system using MySQL database for managing room reservations and customer checkouts.

## Project Structure
```
hotel_project/
├── schema.sql
├── database_handler.py
├── main.py
└── readme.md
```

## Requirements
- Python 3.x
- MySQL Server
- `mysql-connector-python` library

## Installation

1. Install MySQL connector:
```bash
pip install mysql-connector-python
```

2. Create the database:
```bash
mysql -u root -p < schema.sql
```

3. Update credentials in `database_handler.py` if needed.

## Usage

Run the application:
```bash
python main.py
```

### Features
- **View All Rooms**: Display available and booked rooms with pricing
- **Book Room**: Reserve a room by customer name and room number
- **Checkout**: Release a booked room by customer name
- **Exit**: Close the application

## Database Schema

### rooms table
| Column | Type | Details |
|--------|------|---------|
| room_number | INT | Primary Key |
| room_type | VARCHAR(50) | Room category |
| price | DECIMAL(10,2) | Nightly rate |
| is_booked | BOOLEAN | Availability status |

### bookings table
| Column | Type | Details |
|--------|------|---------|
| booking_id | INT | Primary Key, Auto-increment |
| customer_name | VARCHAR(100) | Guest name |
| room_number | INT | Foreign Key |
| booking_date | TIMESTAMP | Reservation time |

## Notes
- Ensure MySQL server is running before starting the application
- Verify database credentials in `database_handler.py`