from db_connection import get_connection

def delete_employee(emp_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM employees
    WHERE id = ?
    """, (emp_id,))

    conn.commit()
    conn.close()

    print("Employee deleted successfully")