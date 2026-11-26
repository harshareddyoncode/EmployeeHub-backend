

from pydantic import BaseModel, Field


class Employee(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=100)
    department: str = Field(min_length=2, max_length=50)


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    age: int | None = Field(default=None, ge=1, le=100)
    department: str | None = Field(default=None, min_length=2, max_length=50)
