
from database.connection import employees_collection

result = employees_collection.update_many(
    {"employee_status": {"$exists": False}},
    {"$set": {"employee_status": "Active"}}
)

print("Matched documents:", result.matched_count)
print("Modified documents:", result.modified_count)
