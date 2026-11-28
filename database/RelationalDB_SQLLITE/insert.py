from db_connection import get_connection

def insert_employee(name, email, salary):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO employees (name, email, salary)
    VALUES (?, ?, ?)
    """, (name, email, salary))

    conn.commit()
    conn.close()

    print("Employee inserted successfully")