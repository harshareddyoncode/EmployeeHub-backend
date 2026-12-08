
from getpass import getpass

from database.connection import users_collection
from services.auth_service import hash_password


new_password = input("Enter new HR password: ")
confirm_password = input("Confirm new HR password: ")

if len(new_password) < 8:
    print("Password must contain at least 8 characters.")

elif new_password != confirm_password:
    print("Passwords do not match.")

else:
    password_hash = hash_password(new_password)

    result = users_collection.update_one(
        {
            "role": "HR",
            "employee_id": "HR-001"
        },
        {
            "$set": {
                "password_hash": password_hash
            }
        }
    )

    if result.matched_count == 1:
        print("HR password reset successfully!")
    else:
        print("HR account not found. Check the user record.")
