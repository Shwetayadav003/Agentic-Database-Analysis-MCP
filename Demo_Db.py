import sqlite3

conn = sqlite3.connect('company.db')
cursor = conn.cursor()

# Create a table
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
''')

# Insert dummy data
employees = [
    (1, 'Alice', 'Engineering', 85000),
    (2, 'Bob', 'Sales', 60000),
    (3, 'Charlie', 'Engineering', 95000),
    (4, 'Diana', 'HR', 55000)
]
cursor.executemany('INSERT OR REPLACE INTO employees VALUES (?, ?, ?, ?)', employees)

conn.commit()
conn.close()
print("Database created successfully!")