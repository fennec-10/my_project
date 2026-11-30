from pydantic import BaseModel, EmailStr, StringConstraints
from typing import Annotated
from my_project.models import UserRole



class StatusResponse(BaseModel):
    status: str


class UserResponce(BaseModel):
    name: str
    email: str


class UserCreate(BaseModel):
    login: Annotated[str, StringConstraints(min_lenght=1)]
    name: Annotated[str, StringConstraints(min_lenght=1)]
    email: EmailStr
    password: Annotated[str, StringConstraints(min_lenght=6, max_lenght=32)]



class PetResponse(BaseModel):
    name: str
    id: int


class PetCreate(BaseModel):
    name: Annotated[str, StringConstraints(min_lenght=1)]