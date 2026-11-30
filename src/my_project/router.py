from typing import Annotated

from fastapi import APIRouter, HTTPException, Request, status, Depends
#from pydantic_core.core_schema import int_schema
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from my_project.schemas import StatusResponse, User, UserResponse, UserCreate, PetResponse, PetCreate
#from my_project.schemas import Pet, PetResponse
from my_project.servisec import UserService, PetService
from my_project.models import User, Pet

router = APIRouter()

def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service

def get_pet_service(request: Request) -> PetService:
    return request.app.state.pet_service

type UserServiceDep = Annotated[UserService, Depends(get_user_service)]
type PetServiceDep = Annotated[PetService, Depends(get_pet_service)]

async def get_session(request:Request):
    session: async_sessionmaker[AsyncSession] = request.app.state.session
    async with session.begin() as sess:
        yield sess

type SessionDep = Annotated[AsyncSession, Depends(get_session)]

#users_database = dict[str, User]
#petsid_database: dict[int, Pet] = dict[int, Pet]()

@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")

#@router.post("/signup", status_code=status.HTTP_201_CREATED)
#def signup(user: User):
  #  if user.login in users_database:
 #       raise HTTPException(status.HTTP_409_CONFLICT)
#    users_database[user.login] = user

@router.post(
        "/signup",
        status_code=status.HTTP_201_CREATED,
)
async def signup(user: UserCreate, user_service: UserServiceDep, session: SessionDep):
     await user_service.signup(user, session)

# @router.get('/users')
# async def get_all_users(user_service: UserServiceDep) -> list[UserResponse]:
#     users = await user_service.get_all()
#     return [UserResponce(
#         name=user.name
#         email=user.email
#         id=user.id
#         login=user.login
#          role=user.role        
#     )
#     for user in users]

@router.get("/users/{id}")
async def get_user_by_id(
    id: int, user_service: UserServiceDep, session: SessionDep)->UserResponse:
    user = await user_service.get_by_id(id, session)
    return UserResponse(
        name=user.name,
        email=user.email,
    )

@router.post('/pet')
async def create_pet(pet_data: PetCreate, pet_service: PetServiceDep) -> dict[str, int | str]:
    pet = await pet_service.create_pet(pet_data)
    return {'id': pet.id, 'message': 'pet created'}


@router.get("/pets/{id}")
async def get_pet_by_id(id: int, pet_service: PetServiceDep)->PetResponse:
    pet = await pet_service.get_pet_by_id(id)
    return PetResponse(
        name=pet.name,
        email=pet.email,
        id=pet.id,
    )


#добавит несколько баз данных для добавления домашнего животного, его айди в виде числа, кличка его например
#два метода для создания и получения

#создать метод для возвращения всех животных, которые зарегестрированые, его айди и все о нем. 

#@router.get("/pets")
#def get_pets() -> list[PetResponse]:
 #   return [ PetResponse(name=pet.name, nickname=pet.nickname) for pet in petid_database.values()]

#@router.post("/create_petid", status_code=status.HTTP_201_CREATED)
#def create_petid(pet: Pet) -> None:
 #   if pet.id in petid_database:
  #      raise HTTPExсeption(status.HTTP_409_CONFLICT)
   # petid_database[pet.id] = pet

#@router.get("/petid/{id}")
#def get_petid(id: int)-> PetResponse:
 #   if id not in petid_database:
  #      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
   # pet = petid_database[id]
    #return PetResponse(name=pet.name, nicknaim=pet.nickname)
