from db_connection import get_connection

def update_employee(emp_id, salary):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE employees
        SET salary = ?
        WHERE id = ?
    """, (salary, emp_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Employee updated successfully")
    else:
        print("Employee ID not found")

    conn.close()