
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "Employee Management System API"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Backend API for managing employees"

# JWT Configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = "HS256"
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = 30
