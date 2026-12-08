from database.connection import users_collection
from services.auth_service import hash_password
from getpass import getpass

email = input("Enter HR email: ")
password = input("Enter HR password: ")

existing_user = users_collection.find_one({
    "email": email
})

if existing_user:
    print("User already exists. No account created.")

else:
    user_data = {
        "email": email,
        "password_hash": hash_password(password),
        "role": "HR",
        "employee_id": "HR-001",
        "is_active": True
    }

    users_collection.insert_one(user_data)

    print("HR account created successfully!")