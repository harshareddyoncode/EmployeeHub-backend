from database.connection import employees_collection

result = employees_collection.create_index("department")

print("Created index:", result)

query = employees_collection.find({
    "department": "IT"
})

print(query.explain())