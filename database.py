
import sqlite3

# Connect to SQLite database
def connect_db():
    import os

    db_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "customer_support.db"
    )

    conn = sqlite3.connect(db_path)
    return conn


# Create customer feedback table
def create_feedback_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER NOT NULL,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Save customer feedback
def save_feedback(rating, feedback):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO feedback (rating, feedback) VALUES (?, ?)",
        (rating, feedback)
    )

    conn.commit()
    conn.close()


# Get all customer feedback
def get_all_feedback():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM feedback ORDER BY id DESC")

    records = cursor.fetchall()

    conn.close()

    return records


# Create customer orders table
def create_orders_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_name TEXT,
            order_date TEXT,
            order_status TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save customer order permanently
def save_order(order_id, customer_name, order_date, order_status):
    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO orders
            (order_id, customer_name, order_date, order_status)
            VALUES (?, ?, ?, ?)
            """,
            (order_id, customer_name, order_date, order_status)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# Update existing customer order
def update_order(order_id, customer_name, order_date, order_status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE orders
        SET customer_name = ?,
            order_date = ?,
            order_status = ?
        WHERE order_id = ?
        """,
        (customer_name, order_date, order_status, order_id)
    )

    conn.commit()
    conn.close()

# Get all customer orders
def get_all_orders():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders ORDER BY order_id")

    records = cursor.fetchall()

    conn.close()

    return records

if __name__ == "__main__":

    create_feedback_table()
    create_orders_table()

    # Test customer feedback
    records = get_all_feedback()

    print("Saved Customer Feedback:")

    for record in records:
        print(record)
if __name__ == "__main__":

    create_feedback_table()
    create_orders_table()

    # Test customer orders
    result = save_order(
        "ORD12345",
        "Charan",
        "2026-12-13",
        "Shipped"
    )
    

    print("ORD12345 save result:", result)

    orders = get_all_orders()

    print("\nSaved Customer Orders:")

    for order in orders:
        print(order)