
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    employee_id: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str
