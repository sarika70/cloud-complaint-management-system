import sqlite3

conn = sqlite3.connect('database.db')

conn.execute('''
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
''')

conn.execute('''
CREATE TABLE complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    text TEXT,
    status TEXT
)
''')

# Create default admin account
conn.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'admin')")

conn.commit()
conn.close()

print("Database created successfully!")
