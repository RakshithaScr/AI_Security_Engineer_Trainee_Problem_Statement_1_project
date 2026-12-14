
import csv
import sqlite3

CSV_FILE = "users.csv"
DATABASE = "users.db"


def create_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            city TEXT
        )
    """)

    cursor.execute("DELETE FROM users")
    conn.commit()

    return conn


def read_csv():
    records = []

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            records.append((
                row["name"],
                row["email"],
                row["city"]
            ))

    return records


def insert_users(conn, records):
    cursor = conn.cursor()

    for name, email, city in records:
        cursor.execute("""
            INSERT INTO users (name, email, city)
            VALUES (?, ?, ?)
        """, (name, email, city))

    conn.commit()

    print("User records inserted successfully!")


def display_users(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, email, city
        FROM users
    """)

    records = cursor.fetchall()

    print("\n========== USER RECORDS ==========")

    for record in records:
        print("\nUser ID:", record[0])
        print("Name:", record[1])
        print("Email:", record[2])
        print("City:", record[3])

    print("\nTotal users retrieved:", len(records))


def main():
    conn = None

    try:
        print("Reading CSV file...")

        records = read_csv()

        print("Records received:", len(records))

        conn = create_database()

        print("Database connected successfully.")

        insert_users(conn, records)

        display_users(conn)

    except FileNotFoundError:
        print("CSV file not found!")

    except (sqlite3.Error, csv.Error, KeyError) as error:
        print("Error:", error)

    finally:
        if conn:
            conn.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()
