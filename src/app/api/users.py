from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.security import get_password_hash
from app.db.session import get_session
from app.models.user import User, UserCreate, UserPublic

router = APIRouter()

SessionDep = Annotated[AsyncSession, Depends(get_session)]

@router.post("/", response_model=UserPublic)
async def create_user(user_in: UserCreate, session: SessionDep):
    # Check if user already exists
    stmt = select(User).where(User.email == user_in.email)
    result = await session.execute(stmt)
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # create instance
    user_db = User.model_validate(
        user_in,
        update={"hashed_password": get_password_hash(user_in.password)}
    )

    session.add(user_db)
    await session.commit()
    await session.refresh(user_db)

    return user_db


@router.get("/", response_model=list[UserPublic])
async def read_users(
    session: SessionDep,
    offset: int = 0,
    limit: int = 100
):
    stmt = select(User).offset(offset).limit(limit)
    result = await session.execute(stmt)
    users = result.scalars().all()
    return users
