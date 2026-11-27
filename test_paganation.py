from services.employee_service import get_employees_paginated

employees = get_employees_paginated(page=1, limit=2)

for employee in employees:
    print(employee)