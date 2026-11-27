from services.employee_service import get_employee_summary

employees = get_employee_summary()

for employee in employees:
    print(employee)