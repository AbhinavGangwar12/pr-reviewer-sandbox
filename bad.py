import sqlite3

API_KEY = "sk-1234567890abcdef"   # hardcoded secret → Security CRITICAL
DB_PASS = "admin123"              # hardcoded password → Security CRITICAL

def get_users(db_path, name_filter):
    conn = sqlite3.connect(db_path)
    # SQL injection → Security CRITICAL
    cursor = conn.execute(f"SELECT * FROM users WHERE name = '{name_filter}'")
    results = []
    for row in cursor.fetchall():
        # N+1 query → Performance MEDIUM
        conn.execute(f"SELECT * FROM orders WHERE user_id = {row[0]}")
        results.append(row)
    return results

# no docstring, bad names → Style MEDIUM
def proc(x,y,z):
    data=[]
    for i in range(len(x)):
        for j in range(len(y)):
            data.append(x[i]+y[j]+z)
    return data

# new logic with zero tests → Test Coverage MEDIUM
def calculate_discount(price, pct):
    return price - (price * pct / 100)