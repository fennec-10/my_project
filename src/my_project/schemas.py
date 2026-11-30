from pydantic import BaseModel, EmailStr, StringConstraints
from typing import Annotated
from my_project.models import UserRole



class StatusResponse(BaseModel):
    status: str


class UserResponce(BaseModel):
    id: int
    login: str
    name: str
    email: str
    role: UserRole


class UserCreate(BaseModel):
    login: Annotated[str, StringConstraints(min_lenght=1)]
    name: Annotated[str, StringConstraints(min_lenght=1)]
    email: EmailStr
    password: Annotated[str, StringConstraints(min_lenght=6, max_lenght=32)]



class PetResponse(BaseModel):
    id: int
    name: str
    


class PetCreate(BaseModel):
    name: Annotated[str, StringConstraints(min_lenght=1)]