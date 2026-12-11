from database.connection import employees_collection

from bson import ObjectId


def get_all_employees():

    employees = list(employees_collection.find())

    for employee in employees:
        employee["_id"] = str(employee["_id"])

    return employees


def add_employee(employee):

    result = employees_collection.insert_one(employee)

    return str(result.inserted_id)


def update_employee(employee_id, updated_employee):

    result = employees_collection.update_one(
        {"_id": ObjectId(employee_id)},
        {"$set": updated_employee}
    )

    if result.matched_count == 0:
        return None

    updated = employees_collection.find_one(
        {"_id": ObjectId(employee_id)}
    )

    updated["_id"] = str(updated["_id"])

    return updated


def delete_employee(employee_id):

    result = employees_collection.delete_one(
        {"_id": ObjectId(employee_id)}
    )

    return result.deleted_count > 0


def update_employee_partial(employee_id, updated_data):

    result = employees_collection.update_one(
        {"_id": ObjectId(employee_id)},
        {"$set": updated_data}
    )

    if result.matched_count == 0:
        return None

    updated = employees_collection.find_one(
        {"_id": ObjectId(employee_id)}
    )

    updated["_id"] = str(updated["_id"])

    return updated


def filter_employees_by_department(department):

    employees = list(
        employees_collection.find({
            "department": {
                "$regex": f"^{department}$",
                "$options": "i"
            }
        })
    )

    for employee in employees:
        employee["_id"] = str(employee["_id"])

    return employees


def get_employee_summary():
    employees = list(
        employees_collection.find(
            {},
            {"name": 1, "department": 1, "_id": 0}
        )
    )
    return employees


# paganation  employees 


def get_employees_paginated(page, limit):
    skip = (page - 1) * limit

    employees = list(
        employees_collection.find()
        .skip(skip)
        .limit(limit)
    )

    for employee in employees:
        employee["_id"] = str(employee["_id"])

    return employees




def get_employee_by_id(employee_id: str):

    employee = employees_collection.find_one({
        "_id": ObjectId(employee_id)
    })

    if employee:
        employee["_id"] = str(employee["_id"])

    return employee