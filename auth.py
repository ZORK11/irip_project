from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
# from models import User  # расскомент при модели
# from schemas import Token
# from security import verify_password, create_access_token

router = APIRouter()

@router.post("/api/login")
async def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#  проверка email + пароль
    return {"message": "Login endpoint placeholder"}