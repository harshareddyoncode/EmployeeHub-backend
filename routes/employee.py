
from fastapi import APIRouter, HTTPException, status, Query, Depends, BackgroundTasks
from models.employee import Employee, EmployeeUpdate
from services import employee_service

from pymongo.errors import PyMongoError

from bson import ObjectId
from routes.auth_router import get_current_user
from routes.auth_router import require_hr

router = APIRouter()

from services.notification_service import send_welcome_email

import json
from config.redis_config import redis_client

# @router.get("/employees")
# def get_employees():

#     try:
#         return employee_service.get_all_employees()

#     except PyMongoError:
#         raise HTTPException(
#             status_code=500,
#             detail="Database error while fetching employees"
#         )
    
@router.get("/employees")
def get_employees(
    current_user: dict = Depends(get_current_user)
):

     cached_employees = redis_client.get("employees")

     if cached_employees:
        print("Redis Cache HIT")
        return json.loads(cached_employees)

     print("Redis Cache MISS")

     employees = employee_service.get_all_employees()

     redis_client.setex(
        "employees",
        60,
        json.dumps(employees)
    )

     employees = employee_service.get_all_employees()
     return employees




@router.post("/employees", status_code=status.HTTP_201_CREATED)
def add_employee(employee: Employee,  background_tasks: BackgroundTasks):
    try:
        employee_id = employee_service.add_employee(
            employee.model_dump()
        )


         # Clear cached employee list
        redis_client.delete("employees")

        background_tasks.add_task(
            send_welcome_email,
            employee.name
        )

        return {
            "message": "Employee added successfully",
            "employee_id": employee_id
        }
    

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while adding employee"
        )




@router.put("/employees/{employee_id}")
def update_employee(employee_id: str, updated_employee: Employee):

    if not ObjectId.is_valid(employee_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid employee ID"
        )

    try:
        result = employee_service.update_employee(
            employee_id,
            updated_employee.model_dump()
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )


        redis_client.delete("employees")

        return {
            "message": "Employee updated successfully",
            "employee": result
        }

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while updating employee"
        )
    



@router.delete("/employees/{employee_id}")
def delete_employee(employee_id: str,  current_user = Depends(require_hr)):

    if not ObjectId.is_valid(employee_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid employee ID"
        )

    try:
        result = employee_service.delete_employee(employee_id)

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

             # Clear old employee cache
        redis_client.delete("employees")
 
        return {
            "message": "Employee deleted successfully"
        }

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while deleting employee"
        )



@router.patch("/employees/{employee_id}")
def update_employee_partial(
    employee_id: str,
    employee_data: EmployeeUpdate
):
    if not ObjectId.is_valid(employee_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid employee ID"
        )

    updated_data = employee_data.model_dump(exclude_unset=True)

    if not updated_data:
        raise HTTPException(
            status_code=400,
            detail="At least one field is required for update"
        )

    try:
        result = employee_service.update_employee_partial(
            employee_id,
            updated_data
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return {
            "message": "Employee updated successfully",
            "employee": result
        }

    except PyMongoError:
        raise HTTPException(
            status_code=500,
            detail="Database error while updating employee"
        )



    
@router.get("/employees/filter")
def filter_employees(department: str = Query(...)):

    return employee_service.filter_employees_by_department(department)



@router.get("/employees/{employee_id}")
def get_employee_by_id(employee_id: str):

    if not ObjectId.is_valid(employee_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid employee ID"
        )

    employee = employee_service.get_employee_by_id(employee_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee