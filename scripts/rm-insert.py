import sqlite3

conn = sqlite3.connect("data/shop.db")

conn.execute("INSERT INTO users VALUES (1,'Alice')")

conn.execute("INSERT INTO orders VALUES (1,1,'Laptop',1200)")
conn.execute("INSERT INTO orders VALUES (2,1,'Mouse',40)")
conn.commit()
conn.close()