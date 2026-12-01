from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from auth import router as auth_router  # Импортируем твой роутер из auth.py

# 1. Создаем приложение (вот тут появляется app!)
app = FastAPI(title="ИРИП МИРЭА API", version="1.0.0")

# 2. Настраиваем CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Подключаем роутер (логин)
app.include_router(auth_router)

# 4. Базовый эндпоинт для проверки
@app.get("/")
def read_root():
    return {"message": "API работает!"}