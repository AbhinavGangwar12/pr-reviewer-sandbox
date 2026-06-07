import sqlite3

API_KEY = "sk-1234567890abcdef"
DB_PASS = "admin123"

def get_users(db_path, name_filter):
    conn = sqlite3.connect(db_path)
    cursor = conn.execute(f"SELECT * FROM users WHERE name = '{name_filter}'")
    results = []
    for row in cursor.fetchall():
        conn.execute(f"SELECT * FROM orders WHERE user_id = {row[0]}")
        results.append(row)
    return results

def proc(x, y, z):
    data = []
    for i in range(len(x)):
        for j in range(len(y)):
            data.append(x[i] + y[j] + z)
    return data

def calculate_discount(price, pct):
    return price - (price * pct / 100)