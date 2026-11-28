from db_connection import get_connection

def read_employee():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")

    records = cursor.fetchall()

    for emp in records:
        print(emp)

    conn.close()