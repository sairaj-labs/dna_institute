from pydantic import BaseModel, EmailStr, Field
from uuid import UUID

from src.genome_project.utils.enum import RoleEnum


class UserCreateSchema(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password:str=Field(...,min_length=1,max_length=72)
    degree: str
    title: str
    passing_year: int


class UserResponseSchema(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: EmailStr

    class Config:
        from_attributes = True

from uuid import UUID


class RoleResponseSchema(BaseModel):

    id: UUID

    name: str

    class Config:
        from_attributes = True

class RegisterResponseSchema(BaseModel):

    message: str

    user: UserResponseSchema

    role: RoleResponseSchema

class UserProfileResponseSchema(BaseModel):

    id: UUID

    first_name: str

    last_name: str

    email: str

    degree: str

    title: str

    passing_year: int

    degree_certificate_url: str | None = None

    user_roles: str | None = None

    class Config:
        from_attributes = True