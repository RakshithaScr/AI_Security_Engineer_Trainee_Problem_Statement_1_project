import requests
import sqlite3

API_URL = "https://openlibrary.org/subjects/science_fiction.json?limit=10"
DATABASE = "books.db"


def fetch_books():
    response = requests.get(API_URL, timeout=20)

    response.raise_for_status()

    data = response.json()

    return data.get("works", [])

def create_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    conn.commit()

    return conn

def process_books(books):
    records = []

    for book in books:
        title = book.get("title", "Unknown")

        authors = book.get("authors", [])

        if authors:
            author = authors[0].get("name", "Unknown")
        else:
            author = "Unknown"

        year = book.get("first_publish_year")

        records.append((title, author, year))

    return records

def save_books(conn, records):
    cursor = conn.cursor()

    for title, author, year in records:

        cursor.execute("""
            SELECT id FROM books
            WHERE title = ?
            AND author = ?
            AND publication_year IS ?
        """, (title, author, year))

        if cursor.fetchone() is None:

            cursor.execute("""
                INSERT INTO books
                (title, author, publication_year)
                VALUES (?, ?, ?)
            """, (title, author, year))

    conn.commit()

    print("Book records saved successfully!")

def display_books(conn):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT title, author, publication_year
        FROM books
    """)

    records = cursor.fetchall()

    print("\n========== RETRIEVED BOOKS ==========")

    for index, record in enumerate(records, start=1):

        print("\nBook:", index)
        print("Title:", record[0])
        print("Author:", record[1])
        print("Publication Year:", record[2] or "Unknown")

    print("\nTotal books retrieved:", len(records))

def main():
    conn = None

    try:
        print("Fetching books from Open Library...")

        books = fetch_books()
        print("Books received:", len(books))

        records = process_books(books)

        conn = create_database()
        print("Database connected successfully.")

        save_books(conn, records)

        display_books(conn)

    except requests.RequestException as error:
        print("API error:", error)

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        if conn:
            conn.close()
            print("\nDatabase connection closed.")


if __name__ == "__main__":
    main()


