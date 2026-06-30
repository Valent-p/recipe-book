from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    fullname: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    fullname: str
    created_at: datetime
    
    class ConfigDict:
        from_attributes = True #  Allows Pydantic to read SQLAlchemy objects

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None