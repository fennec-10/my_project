from my_project.models import User, UserRole, Pet
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

class UserRepository:
    def __init__(self): ...


    async def save(self, user: User, session: AsyncSession):
        session.add(user)
        await session.commit()
    
    async def get_by_id(self, id: int, session: AsyncSession) -> User | None:
        return await session.get(User,id)

    #async def get_by_login(self, login:str, ) -> User | None:
    #    for user in self.__table.values():
    #        if user.login==login:
    #            return user
    #    return None

    #async def get_by_email(self, email:str) -> User | None:
    #    for user in self.__table.values():
    #        if user.email==email:
    #            return user
    #    return None
    
    async def get_all(self, session: AsyncSession) -> list[User]:
        q = select(User).order_by(User.id)
        s = await session.execute(q)
        return list(s.scalars().all())


class PetRepository:
    def __init__(self):
        self.__last_id = 0
        self.__table = dict[int, Pet]()

    async def save(self, pet: Pet) -> Pet | None:
        self.__last_id += 1
        pet.id = self.__last_id
        self.__table[self.__last_id] = pet

    async def get_by_id(self, id:int) -> Pet | None:
        return self.__table.get(id)
    
    async def get_all(self) -> list[Pet]:
        return list(self.__table.values())