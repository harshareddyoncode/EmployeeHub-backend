
from pymongo import MongoClient

MONGO_URL = "mongodb://127.0.0.1:27017"

client = MongoClient(MONGO_URL)

db = client["EmployeeHub"]

employees_collection = db["employees"]
users_collection = db["users"]


def get_database():
    return db


try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as error:
    print("MongoDB connection failed:", error)