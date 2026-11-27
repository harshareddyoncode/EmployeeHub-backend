
from database.connection import employees_collection
from datetime import datetime, timezone

migration_history = employees_collection.database["migration_history"]

migration_history.update_one(
    {"version": 1},
    {
        "$setOnInsert": {
            "description": "Add employee_status field",
            "applied_at": datetime.now(timezone.utc)
        }
    },
    upsert=True
)

print("Migration V1 recorded successfully")

