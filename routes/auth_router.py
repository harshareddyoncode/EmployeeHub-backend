
from fastapi import APIRouter, HTTPException,Depends
from models.user_model import UserCreate, UserLogin
from services.auth_service import ( create_user, authenticate_user, create_access_token, verify_access_token )


from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from bson import ObjectId

from database.connection import users_collection


auth_router = APIRouter(prefix="/auth", tags=["Authentication"])


@auth_router.post("/register")
def register_user(user: UserCreate):

    user_data = user.model_dump()

    user_id = create_user(user_data)

    if user_id is None:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return {
        "message": "User registered successfully",
        "user_id": user_id
    }



# @auth_router.post("/login")
# def login_user(user: UserLogin):

#     authenticated_user = authenticate_user(
#         user.email,
#         user.password
#     )

#     if authenticated_user is None:
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid email or password"
#         )

#     return {
#         "message": "Login successful",
#         "user_id": str(authenticated_user["_id"]),
#         "email": authenticated_user["email"],
#         "role": authenticated_user["role"]
#     }



@auth_router.post("/login")
def login_user(user: UserLogin):

    authenticated_user = authenticate_user(
        user.email,
        user.password
    )

    if authenticated_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        str(authenticated_user["_id"]),
        authenticated_user["role"]
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": str(authenticated_user["_id"]),
        "email": authenticated_user["email"],
        "role": authenticated_user["role"]
    }



security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    # Step 1: Extract JWT token
    token = credentials.credentials

    # Step 2: Verify JWT token
    payload = verify_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    # Step 3: Extract user ID from token
    try:
        user_id = ObjectId(payload["sub"])

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    # Step 4: Find user in MongoDB
    user = users_collection.find_one(
        {"_id": user_id}
    )

    # Step 5: Check user availability
    if user is None or not user.get("is_active", True):
        raise HTTPException(
            status_code=401,
            detail="User account is unavailable"
        )

    # Step 6: Return authenticated user
    return user



def require_hr(current_user = Depends(get_current_user)):

    if current_user["role"] != "HR":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    return current_user