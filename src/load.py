
import sqlite3

def load_data(data):

    print("Starting data loading...")

    # Connect to SQLite database
    connection = sqlite3.connect("database/sales.db")

    # Store data in sales table
    data.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Data loaded successfully!")
