from enum import StrEnum

from pydantic import BaseModel
from my_project.db import Base

from sqlalchemy.orm import Mapped, mapped_column

class UserRole(StrEnum):
    USER = "USER"
    ADMIN = "ADMIN"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column()
    name: Mapped[str] = mapped_column()
    role: Mapped[UserRole] = mapped_column()
    email: Mapped[str] = mapped_column()
    password: Mapped[str] = mapped_column()

class Pet(BaseModel):
    __tablename__ = "pets"
    id: Mapped[int] = mapped_column(primary_key=True)
    nickname: Mapped[str] = mapped_column()


