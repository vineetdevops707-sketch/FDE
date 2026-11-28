from create_table import create_table
from insert import insert_employee
from read import read_employee
from update import update_employee
from delete import delete_employee

# Create table
create_table()

# Insert employee
insert_employee("Vineet", "vineet@gmail.com", 60000)

# Read employees
print("\nEmployee Records:")
read_employee()

# Update employee
update_employee(1, 75000)

# Read updated records
print("\nUpdated Employee Records:")
read_employee()

# Delete employee
# delete_employee(1)