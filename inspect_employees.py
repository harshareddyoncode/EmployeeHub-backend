from database.connection import employees_collection

employees = list(employees_collection.find())

print("Total employees:", len(employees))

for employee in employees:
    print(employee)