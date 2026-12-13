from my_project.models import User, UserRole, Pet
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession



class UserRepository:
    async def save(self, user: User, session: AsyncSession) -> None:
        session.add(user)
        await session.flush()
    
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
    
    async def get_by_login(self, login: str, session: AsyncSession) -> User | None:
        q = select(User).where(User.login == login)
        s = await session.execute(q)
        return s.scalar_one_or_none()

    async def get_by_email(self, email: str, session: AsyncSession) -> User | None:
        q = select(User).where(User.email == email)
        s = await session.execute(q)
        return s.scalar_one_or_none()

    async def get_by_role(self, role: UserRole, session: AsyncSession) -> list[User]:
        q = select(User).where(User.role == role).order_by(User.id)
        s = await session.execute(q)
        return list(s.scalars().all())



    async def get_by_name(self, name: str, session: AsyncSession) -> list[User]:
        q = select(User).where(User.name.ilike(f"%{name}%")).order_by(User.id)
        s = await session.execute(q)
        return s.scalars().all()




    async def get_all(self, session: AsyncSession,
                      name: str | None = None,
                      role: UserRole | None = None,) -> list[User]:
        q = select(User)
        if name:
            q = q.where(User.name.ilike(f"%{name}%"))
        if role:
            q = q.where(User.role == role)
        q = q.order_by(User.id)
        s = await session.execute(q)
        return s.scalars().all()


class PetRepository:
    async def save(self, pet: Pet, session: AsyncSession) -> None:
        session.add(pet)
        await session.flush()
    
    async def get_by_id(self, id: int, session: AsyncSession) -> Pet | None:
        return await session.get(Pet,id)

    async def get_by_name(self, name: str, session: AsyncSession) -> list[Pet]:
        q = select(Pet).where(Pet.name.ilike(f"%{name}%")).order_by(Pet.id)
        s = await session.execute(q)
        return s.scalars().all()

    async def get_all(self, session: AsyncSession,
                      name: str | None = None) -> list[Pet]:
        q = select(Pet)
        if name:
            q = q.where(Pet.name.ilike(f"%{name}%"))
        q = q.order_by(Pet.id)
        s = await session.execute(q)
        return s.scalars().all()

    


#class PetRepository:
#    def __init__(self):
#        self.__last_id = 0
#        self.__table = dict[int, Pet]()

#    async def save(self, pet: Pet) -> Pet | None:
#        self.__last_id += 1
#        pet.id = self.__last_id
#        self.__table[self.__last_id] = pet

#    async def get_by_id(self, id:int) -> Pet | None:
#        return self.__table.get(id)
    
#    async def get_all(self) -> list[Pet]:
#        return list(self.__table.values())


