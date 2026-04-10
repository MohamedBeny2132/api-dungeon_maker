from pydantic import BaseModel, EmailStr
from datetime import datetime

class LoginDTO(BaseModel):
    email: EmailStr
    password: str

class RegisterDTO(BaseModel):
    email: EmailStr
    password: str

class TokenPayload(BaseModel):
    user_id: str
    exp: datetime
    iat: datetime