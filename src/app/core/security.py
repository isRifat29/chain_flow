from datetime import datetime,timedelta,timezone
from typing import Any
import jwt
from pwdlib import PasswordHash
from app.core.config import settings

# password context (Argon2 Configuration)
password_context = PasswordHash.recommended()

def verify_password(plain_password: str, hashed_password:str) -> bool:
    return password_context.verify(plain_password,hashed_password)

def get_password_hash(password: str) -> str:
    return password_context.hash(password)

def create_access_token(subject: str | Any, expires_delta: timedelta | None = None)-> str:
    """Generate JWT Token"""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode,settings.SECRET_KEY,algorithm="HS256")
    return encoded_jwt
    