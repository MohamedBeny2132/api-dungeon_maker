from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserCreateDTO(BaseModel):
    email: EmailStr = Field(..., description="L'adresse email de l'utilisateur")
    password: str = Field(..., min_length=8, description="Le mot de passe (min 8 caractères)")

# DTO pour la connexion de l'utilisateur (Login)
class UserLoginDTO(BaseModel):
    email: EmailStr
    password: str

# DTO pour renvoyer les données de l'utilisateur (sans le mot de passe)
class UserResponseDTO(BaseModel):
    user_id: str = Field(..., description="ID unique de l'utilisateur")
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True  # Permet la conversion depuis des objets SQLAlchemy/BDD

# DTO pour la mise à jour (Update)
class UserUpdateDTO(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=8)
