import sqlite3

conn = sqlite3.connect("data/events.db")


cursor = conn.execute(
    "SELECT AVG(temperature) FROM events"
)
result = cursor.fetchone()

print(result[0])