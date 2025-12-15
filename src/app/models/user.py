from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field

# Base class (shared properties)
class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    full_name: str | None = None
    is_active: bool = True

# DB Table (Internal Use only)
# table=true , tells SQLModel to create a table in DB
class User(UserBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    hashed_password: str
    
# The input Schema (Register)
# We add password here, but NOT in the database model directly
class UserCreate(UserBase):
    full_name: str
    email: str = Field(unique=True, index=True)
    password: str

# The output Schema (Public Profile)
# We remove sensitive data here
class UserPublic(UserBase):
    id: UUID
    full_name: str

