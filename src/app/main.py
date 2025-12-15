from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import settings
from app.db.session import engine
from app.models.user import User # (Required for create_all)
from app.api import users
from sqlmodel import text,SQLModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 Starting up...")
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    yield
    print("🛑 Shutting down...")

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

app.include_router(users.router, prefix="/users",tags=["Users"])

@app.get("/health")
async def health_check():
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
        return {"status": "healthy", "db":"connected"}
    except Exception as e:
        return {"status":"unhealthy","db": str(e)}