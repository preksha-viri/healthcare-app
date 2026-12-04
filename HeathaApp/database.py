import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "healthcare.db"


def initialize_database():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id TEXT PRIMARY KEY,
                booking_type TEXT NOT NULL,
                item_name TEXT NOT NULL,
                provider_name TEXT NOT NULL,
                location TEXT,
                amount REAL,
                booking_date TEXT,
                booking_time TEXT,
                patient_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT
            )
        """)

        columns = [
            column[1]
            for column in connection.execute(
                "PRAGMA table_info(bookings)"
            ).fetchall()
        ]

        if "status" not in columns:
            connection.execute("""
                ALTER TABLE bookings
                ADD COLUMN status TEXT NOT NULL DEFAULT 'Confirmed'
            """)

def save_booking(booking):
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            INSERT OR REPLACE INTO bookings (
                booking_id,
                booking_type,
                item_name,
                provider_name,
                location,
                amount,
                booking_date,
                booking_time,
                patient_name,
                phone,
                email
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            booking["booking_id"],
            booking["booking_type"],
            booking["item_name"],
            booking["provider_name"],
            booking.get("location", ""),
            booking.get("amount"),
            booking.get("booking_date", ""),
            booking.get("booking_time", ""),
            booking["patient_name"],
            booking["phone"],
            booking.get("email", "")
        ))
        
def get_booking(booking_id):
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        result = connection.execute(
            "SELECT * FROM bookings WHERE booking_id = ?",
            (booking_id.strip().upper(),)
        ).fetchone()

        return dict(result) if result else None      
    
def cancel_booking(booking_id):
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            UPDATE bookings
            SET status = 'Cancelled'
            WHERE booking_id = ?
            """,
            (booking_id,)
        )
        return connection.total_changes > 0  
    
def get_all_bookings(phone):
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        results = connection.execute(
            """
            SELECT * FROM bookings
            WHERE phone = ?
            ORDER BY rowid DESC
            """,
            (phone,)
        ).fetchall()

        return [dict(row) for row in results]
    
# def get_all_bookings(phone):
#     with sqlite3.connect(DATABASE_PATH) as connection:
#         connection.row_factory = sqlite3.Row

#         results = connection.execute(
#             """
#             SELECT * FROM bookings
#             WHERE phone = ?
#             ORDER BY rowid DESC
#             """,
#             (phone,)
#         ).fetchall()

#         return [dict(row) for row in results]

# def get_booking(booking_id):
#     with sqlite3.connect(DATABASE_PATH) as connection:
#         connection.row_factory = sqlite3.Row

#         result = connection.execute(
#             "SELECT * FROM bookings WHERE booking_id = ?",
#             (booking_id,)
#         ).fetchone()

#         return dict(result) if result else None