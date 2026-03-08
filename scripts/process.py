import sqlite3, json

conn = sqlite3.connect("data/events.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS events (
             timestamp TEXT,
             sensor_id INTEGER,
             temperature REAL
             )""")

with open("data/events.log", "r") as f:
    for line in f:
        event = json.loads(line)
        conn.execute("INSERT INTO events (timestamp, sensor_id, temperature) VALUES (?, ?, ?)",
                     (event["timestamp"], event["sensor_id"], event["temperature"]))
conn.commit()
conn.close()