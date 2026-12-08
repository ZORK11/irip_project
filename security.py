import os
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from database import get_db, Session
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from models import User
from pwdlib.hashers.bcrypt import BcryptHasher
from pwdlib.hashers.argon2 import Argon2Hasher

load_dotenv()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

SECRET_KEY = os.getenv("SECRET_KEY", "super_secret_key_change_me_later")
if SECRET_KEY == "super_secret_key_change_me_later":
    import warnings

    warnings.warn("Set a unique SECRET_KEY in .env before deployment", RuntimeWarning)
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 1440))

password_hash = PasswordHash((
    Argon2Hasher(),   # новые пароли будут хешироваться Argon2id
    BcryptHasher(),   # поддержка старых хешей из passlib/bcrypt
))


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверка пароля с хешем"""
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Хеширование пароля"""
    return password_hash.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Создание JWT токена"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    sub = payload.get("sub")
    user_id = int(sub)
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user