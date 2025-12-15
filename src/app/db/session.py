from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from app.core.config import settings


#DB Engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo =True
)

# The Session Factory
# expire_on_commit=False is crucial for Async usage
async_session_maker = async_sessionmaker(
    engine,class_=AsyncSession,expire_on_commit=False
)

# Dependency
async def get_session()-> AsyncGenerator[AsyncSession,None]:
    async with async_session_maker() as session:
        yield session

