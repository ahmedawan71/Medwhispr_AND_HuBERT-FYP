import sqlite3
conn = sqlite3.connect("backend_app/data/app.db")
print(conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall())
conn.close()