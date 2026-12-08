
from pwdlib import PasswordHash
from database.connection import users_collection

import jwt
from datetime import datetime, timedelta, timezone

from config.settings import (
    JWT_SECRET_KEY,
    JWT_ALGORITHM,
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES
)


password_hash = PasswordHash.recommended()


def hash_password(password: str):
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str):
    return password_hash.verify(plain_password, hashed_password)


def create_user(user_data: dict):
    existing_user = users_collection.find_one({
        "email": user_data["email"]
    })

    if existing_user:
        return None

    user_data["password_hash"] = hash_password(
        user_data.pop("password")
    )

    user_data["role"] = "Employee"
    
    result = users_collection.insert_one(user_data)

    return str(result.inserted_id)

def authenticate_user(email: str, password: str):

    user = users_collection.find_one({
        "email": email
    })

    if user is None:
        return None

    if verify_password(password, user["password_hash"]):
        return user
    else:
        return None




def create_access_token(user_id: str, role: str):

    payload = {
        "sub": user_id,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(
            minutes=JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
    }

    token = jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

    return token




def verify_access_token(token: str):

    try:
        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        return payload

    except jwt.InvalidTokenError:
        return None
