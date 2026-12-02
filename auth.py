from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
# from models import User  # раскомментируешь, когда Саня сделает модель
# from schemas import Token
# from security import verify_password, create_access_token

router = APIRouter()

@router.post("/api/login")
async def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # TODO: Реализовать проверку email + пароль
    # user = db.query(User).filter(User.email == form.username).first()
    # if not user or not verify_password(form.password, user.password_hash):
    #     raise HTTPException(status_code=401, detail="Неверный email или пароль")
    # token = create_access_token({"sub": str(user.id)})
    # return {"access_token": token, "token_type": "bearer"}
    return {"message": "Login endpoint placeholder"}