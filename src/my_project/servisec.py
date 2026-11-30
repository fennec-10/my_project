from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from my_project.models import User, UserRole, Pet
from my_project.schemas import UserCreate, PetCreate
from my_project.repositories import UserRepository, PetRepository, session
from my_project.schemas import UserCreate


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user_repository: UserRepository):
        all_users = await self.__user_repository.get_all(session)

        if len(all_users)==0:
             role = UserRole.ADMIN
        else:
             role = UserRole.USER

        #if await self.__user_repository.get_by_login(user_data.login):
         #   raise HTTPException(status.HTTP_409_CONFLICT)
        #if await self.__user_repository.get_by_email(user_data.email):
        #    raise HTTPException(status.HTTP_409_CONFLICT)
        #all_users = await self.__user_repository.get_all()
        #role = UserRole.ADMIN if len(all_users)==0 else UserRole.USER
        

        model = User(
            #id = 0,
            login=user_data.login,
            name=user_data.name,
            role=role,
            email=user_data.email,
            password=user_data.password,
        )
        
        await self.__user_repository.save(model, session)

        return model

    
    async def get_by_id(self,  id: int, session: AsyncSession) -> User:
        model = await self.__user_repository.get_by_id(id)
        if model is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail="User was not found",
            )
        return model

    async def get_all(self, session: AsyncSession) -> list[User]:
        return await self.__user_repository.get_all(session)

class PetService:
    def __init__(self, pet_repository: PetRepository, session: AsyncSession):
        self.__pet_repository = pet_repository

    async def create_pet(self, pet_data: PetCreate, session: AsyncSession) -> Pet:
         pet=Pet(id=0, name=pet_data.name)
         await self.__pet_repository.save(pet)
         return pet

    async def get_by_id(self,  id: int, session: AsyncSession) -> User:
            model = await self.__pet_repository.get_by_id(id)
            if Pet is None:
                raise HTTPException(
                    status.HTTP_404_NOT_FOUND,
                    detail="User was not found",
                )
            return Pet
    
    async def get_all_pets(self, session: AsyncSession) -> list[Pet]:
            return await self.__pet_repository.get_all()
    