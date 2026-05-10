import sqlite3

conn = sqlite3.connect("data/history.db",
                       check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
id INTEGER PRIMARY KEY AUTOINCREMENT,
query TEXT,
result TEXT
)
""")

conn.commit()

def save_history(query, result):

    cursor.execute(
        "INSERT INTO history(query, result) VALUES (?, ?)",
        (query, result)
    )

    conn.commit()

def get_history():

    cursor.execute(
        "SELECT * FROM history"
    )

    return cursor.fetchall()