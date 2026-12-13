import csv
import sqlite3

CSV_FILE = "users.csv"
DATABASE = "users.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")

try:
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            cursor.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (row["name"], row["email"]))

    conn.commit()

    print("CSV data imported successfully!")

    cursor.execute("SELECT * FROM users")

    for user in cursor.fetchall():
        print(user)

except FileNotFoundError:
    print("Error: users.csv file not found.")

except (KeyError, csv.Error) as error:
    print("CSV format error:", error)

finally:
    conn.close()