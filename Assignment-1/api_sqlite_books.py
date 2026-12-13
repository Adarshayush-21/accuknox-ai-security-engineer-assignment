import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json?q=python"

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

try:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    for book in data.get("docs", [])[:20]:
        title = book.get("title")
        author = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    conn.commit()

    print("\nBooks retrieved and stored successfully!\n")

    cursor.execute("""
        SELECT title, author, publication_year FROM books
    """)

    for record in cursor.fetchall():
        print(record)

except requests.RequestException as error:
    print("API Error:", error)

finally:
    conn.close()