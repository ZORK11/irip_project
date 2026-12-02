from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base, get_db, Session
from models import Student
from auth import router as auth_router  # Импортируем твой роутер из auth.py

Base.metadata.create_all(bind=engine)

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
def read_root(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    return {"students": students}

@app.post('/create_student/{name}')
def add_student(name, db: Session = Depends(get_db)):
    student = Student(name = name)
    db.add(student)
    db.commit()

