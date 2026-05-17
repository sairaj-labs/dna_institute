from pydantic import BaseModel,EmailStr,Field
from src.genome_project.users.user_schema import UserCreateSchema
class UserBase(UserCreateSchema):
    pass

class UserLogin(BaseModel):
    email:EmailStr
    password:str=Field(...,min_length=1,max_length=72)

class LoginTokenResponse(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str="bearer"

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class NewAccessTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"