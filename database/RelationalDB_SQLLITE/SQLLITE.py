
import sqlite3

# 1. Connect to SQLite database
conn = sqlite3.connect("employee.db")

# 2. Create cursor
cursor = conn.cursor()

# 3. Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    salary REAL
)
""")

# 4. Insert employee records
cursor.execute("""
INSERT INTO employees (name, email, salary)
VALUES (?, ?, ?)
""", ("Vineet", "vineet@gmail.com", 60000))

conn.commit()

# 5. Read employee records
cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

print("Employee Records:")

for emp in employees:
    print(emp)

# 6. Update employee salary
cursor.execute("""
UPDATE employees
SET salary = ?
WHERE name = ?
""", (75000, "Vineet"))

conn.commit()

# 7. Delete employee record
# cursor.execute("DELETE FROM employees WHERE name = ?", ("Vineet",))
# conn.commit()

# 8. Close database connection
conn.close()
