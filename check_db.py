import sqlite3
import os

# change this to the exact DB filename your app uses, or build it from your project path
db_path = os.path.join(os.path.dirname(__file__), 'rms.db')  
print("Checking DB:", db_path)
print("Exists:", os.path.exists(db_path))

conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print("Tables:", tables)
conn.close()
