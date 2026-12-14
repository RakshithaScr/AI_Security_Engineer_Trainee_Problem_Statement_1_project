import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM books")

records = cursor.fetchall()

for record in records:
    print(record)

conn.close()