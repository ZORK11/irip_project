from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import get_db
from models import Role, User
from security import create_access_token, get_password_hash, verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Регистрация нового пользователя"""
    email = form.username.strip().lower()
    if not email or not form.password:
        raise HTTPException(status_code=400, detail="Email и пароль обязательны")

    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=409, detail="Пользователь с таким email уже существует")

    student_role = db.query(Role).filter(Role.name == "student").first()
    if student_role is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Роль student не настроена в базе данных",
        )

    user = User(
        fio=email.split("@", maxsplit=1)[0],
        email=email,
        password_hash=get_password_hash(form.password),
        role_id=student_role.id,
    )
    db.add(user)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(user)
    return {"id": user.id, "email": user.email, "fio": user.fio}


@router.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Вход в систему, возвращает JWT токен"""
    email = form.username.strip().lower()
    user = db.query(User).filter(User.email == email).first()

    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный email или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}
