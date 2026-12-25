from pydantic import BaseModel, EmailStr, Field
from enum import Enum


class Status(str, Enum):
    active = "active"
    inactive = "inactive"


class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=255,
                      description="User's full name")
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=6, description="User's password")
    status: Status = Field(Status.active, description="User's status")


class UserUpdate(UserCreate):
    name: str | None = Field(None, min_length=2, max_length=255,
                             description="User's full name")
    email: EmailStr | None = Field(None, description="User's email address")
    password: str | None = Field(
        None, min_length=6, description="User's password")
    status: Status | None = Field(None, description="User's status")


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    status: str

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    status: str
    access_token: str
