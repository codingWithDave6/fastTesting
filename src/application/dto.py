from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr


class UserRequestDTO(BaseModel):
    email: EmailStr
    name: str
    identification: int


class UserResponseDTO(BaseModel):
    id: UUID
    email: EmailStr
    name: str
    identification: int
    created_at: datetime


class Config:
        from_attributes = True

