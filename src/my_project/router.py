from typing import Annotated

from fastapi import APIRouter, HTTPException, Request, status, Depends, Query
#from pydantic_core.core_schema import int_schema
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from my_project.schemas import StatusResponse, User, UserResponse, UserCreate, PetResponse, PetCreate
#from my_project.schemas import Pet, PetResponse
from my_project.servisec import UserService, PetService
from my_project.models import User, UserRole, Pet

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



@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")



@router.post(
        "/signup",
        status_code=status.HTTP_201_CREATED,
)
async def signup(user: UserCreate, user_service: UserServiceDep, session: SessionDep):
     await user_service.signup(user, session)

#фильтр(name, role)
@router.get('/users')
async def get_all_users(user_service: UserServiceDep, session: SessionDep, 
                        name: str | None = None,
                        role: UserRole | None = None) -> list[UserResponse]:
     users = await user_service.get_all(session, name=name, role=role)
     return [to_user_response(us) for us in users]

@router.get("/user/role/{role}")
async def get_users_by_role(role: UserRole,
                            user_service: UserServiceDep, session: SessionDep) -> list[UserResponse]:
    users = await user_service.get_by_role(role, session)
    return [to_user_response(us) for us in users]

@router.get('/users/search')
async def search_users(name: Annotated[str, Query(min_lenght=1)],
                       user_service:UserServiceDep,
                       session: SessionDep) -> list[UserResponse]:
     users = await user_service.search_by_name(name, session)
     return [to_user_response(us) for us in users]


@router.get("/users/{id}")
async def get_user_by_id(
    id: int, user_service: UserServiceDep, session: SessionDep)->UserResponse:
    user = await user_service.get_by_id(id, session)
    return to_user_response(user)




@router.post("/pets", status_code=status.HTTP_201_CREATED)
async def create_pet(pet: PetCreate,
                     pet_service: PetServiceDep,
                     session: SessionDep) -> PetCreatedResponse:
    pet = await pet_service.create_pet(pet, session)
    return {'id': pet.id, 'soo':'pet create'}


@router.get("/pets")
async def get_all_pets(pet_service: PetServiceDep,
                     session: SessionDep,
                     nickname: str | None = None) -> list[PetResponce]:
    pets = await pet_service.get_all_pets(nickname, session)
    return [to_pet_responce(pet) for pet in pets]


@router.get('/pets/search')
async def search_pets(nickname: Annotated[str, Query(min_lenght=1)],
                       pet_service:UserServiceDep,
                       session: SessionDep) -> list[PetResponse]:
     pets = await pet_service.search_by_nickname(nickname, session)
     return [to_pet_response(pet) for pet in pets]




@router.get("/pets/{id}")
async def get_pet_by_id(id: int, pet_service: PetServiceDep, session: SessionDep)->PetResponse:
    pet = await pet_service.get_pet_by_id(id)(id, session)
    return to_pet_response(pet)

