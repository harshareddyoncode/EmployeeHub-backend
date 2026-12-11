
from repositories import employee_repository


def get_all_employees():
    return employee_repository.get_all_employees()

def add_employee(employee):
    return employee_repository.add_employee(employee)


def update_employee(employee_id, updated_employee):
    return employee_repository.update_employee(
        employee_id,
        updated_employee
    )


def delete_employee(employee_id):
    return employee_repository.delete_employee(employee_id)


def filter_employees_by_department(department):
    return employee_repository.filter_employees_by_department(
        department
    )


def get_employee_summary():
    return employee_repository.get_employee_summary()



def get_employees_paginated(page, limit):
    return employee_repository.get_employees_paginated(page, limit)


def update_employee_partial(employee_id, updated_data):
    return employee_repository.update_employee_partial(
        employee_id,
        updated_data
    )


def get_employee_by_id(employee_id):
    return employee_repository.get_employee_by_id(employee_id)



