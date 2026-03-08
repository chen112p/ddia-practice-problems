import sqlite3
conn = sqlite3.connect("data/shop.db")
cursor = conn.execute("""
SELECT users.name, SUM(orders.price) AS total_spent
FROM users
JOIN orders ON users.id = orders.user_id
GROUP BY users.name"""
)

print(cursor.fetchall())