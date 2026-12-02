"""
seed.py — синтетические данные для «Кубка ИРИП».

Использование:
    python seed.py           # засеять (если БД пустая)
    python seed.py --reset   # очистить и засеять заново

Требования:
    pip install passlib[bcrypt]
"""

import sys
from datetime import datetime, timedelta

from passlib.context import CryptContext
from sqlalchemy import select

from database import Session
from models import (
    Role, Group, User, Category, Event, Registration,
    Schedule, Debt, Retake, News, Notification,
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DEMO_PASSWORD = "password123"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


# ────────────────────────────────────────────────────────────
#  RESET
# ────────────────────────────────────────────────────────────
def reset_database(db):
    """Удаляем все данные в порядке, обратном FK-зависимостям."""
    print("⚠️  Сбрасываю БД...")
    for model in [Notification, News, Retake, Debt, Registration,
                  Event, Category, Schedule, User, Group, Role]:
        db.query(model).delete()
    db.commit()
    print("✅ БД очищена")


# ────────────────────────────────────────────────────────────
#  SEEDERS
# ────────────────────────────────────────────────────────────
def seed_roles(db):
    roles = {
        "student":   Role(name="student"),
        "organizer": Role(name="organizer"),
        "admin":     Role(name="admin"),
    }
    db.add_all(roles.values())
    db.flush()
    return roles


def seed_groups(db):
    groups = [
        Group(name="ИУ7-45Б",  faculty="ИУ",  course=3),
        Group(name="ИУ7-44Б",  faculty="ИУ",  course=3),
        Group(name="ИУ7-43Б",  faculty="ИУ",  course=4),
        Group(name="БМТ2-51Б", faculty="БМТ", course=2),
        Group(name="СМ9-41Б",  faculty="СМ",  course=4),
    ]
    db.add_all(groups)
    db.flush()
    return groups


def seed_users(db, roles, groups):
    pwd = hash_password(DEMO_PASSWORD)

    students = [
        # 1. Полный профиль (phone + telegram) — happy path
        User(fio="Иванов Иван Иванович", email="ivanov@bmstu.ru",
             phone="+79161234567", telegram="@ivanov_ii",
             password_hash=pwd, email_verified=True,
             role_id=roles["student"].id, group_id=groups[0].id),
        # 2. Только telegram — для проверки «phone или tg хватает»
        User(fio="Петров Пётр Петрович", email="petrov@bmstu.ru",
             phone=None, telegram="@petrov_pp",
             password_hash=pwd, email_verified=True,
             role_id=roles["student"].id, group_id=groups[0].id),
        # 3. Только phone
        User(fio="Сидорова Анна Сергеевна", email="sidorova@bmstu.ru",
             phone="+79161234569", telegram=None,
             password_hash=pwd, email_verified=True,
             role_id=roles["student"].id, group_id=groups[1].id),
        # 4. НЕТ phone и НЕТ tg → тест UC4a (422 CONTACTS_REQUIRED)
        User(fio="Кузнецов Дмитрий Андреевич", email="kuznetsov@bmstu.ru",
             phone=None, telegram=None,
             password_hash=pwd, email_verified=False,
             role_id=roles["student"].id, group_id=groups[2].id),
        # 5. Полный профиль, другая группа
        User(fio="Морозова Ольга Викторовна", email="morozova@bmstu.ru",
             phone="+79161234575", telegram="@morozova_ov",
             password_hash=pwd, email_verified=True,
             role_id=roles["student"].id, group_id=groups[1].id),
    ]

    organizers = [
        User(fio="Смирнов Алексей Владимирович", email="smirnov@bmstu.ru",
             phone="+79161234571", telegram="@smirnov_av",
             password_hash=pwd, email_verified=True,
             role_id=roles["organizer"].id, group_id=groups[0].id),
        User(fio="Волкова Мария Игоревна", email="volkova@bmstu.ru",
             phone="+79161234572", telegram="@volkova_mi",
             password_hash=pwd, email_verified=True,
             role_id=roles["organizer"].id, group_id=groups[1].id),
    ]

    admin = User(fio="Админов Админ Админович", email="admin@bmstu.ru",
                 phone="+79161234573", telegram="@admin_bmstu",
                 password_hash=pwd, email_verified=True,
                 role_id=roles["admin"].id, group_id=groups[0].id)

    db.add_all(students + organizers + [admin])
    db.flush()
    return students, organizers, admin


def seed_categories(db):
    categories = [
        Category(name="Пара",        color="#2563eb"),  # синий
        Category(name="Активность",  color="#16a34a"),  # зелёный
        Category(name="Контрольная", color="#dc2626"),  # красный
        Category(name="Дедлайн",     color="#f59e0b"),  # оранжевый
        Category(name="Мероприятие", color="#8b5cf6"),  # фиолетовый
    ]
    db.add_all(categories)
    db.flush()
    return categories


def seed_events(db, organizers, categories):
    now = datetime.now()
    events = [
        # 1. Открытое, есть места, будущее → happy path для UC4
        Event(title="Хакатон ИУ7 2026",
              description="48-часовой хакатон по веб-разработке. "
                          "Призы, менторы, еда.",
              start_at=now + timedelta(days=7, hours=10),
              end_at=now + timedelta(days=9, hours=18),
              location="Корпус ИУ, ауд. 301",
              capacity=50, taken_seats=0, registration_open=True,
              category_id=categories[4].id, organizer_id=organizers[0].id),

        # 2. Открытое, лекция
        Event(title="Открытая лекция: Введение в FastAPI",
              description="Для всех желающих. Про async, DI, Pydantic.",
              start_at=now + timedelta(days=3, hours=18),
              end_at=now + timedelta(days=3, hours=20),
              location="Б-204",
              capacity=100, taken_seats=0, registration_open=True,
              category_id=categories[1].id, organizer_id=organizers[0].id),

        # 3. Открытое, контест
        Event(title="Соревнования по программированию",
              description="Командный контест по алгоритмам. Команды по 3.",
              start_at=now + timedelta(days=14, hours=10),
              end_at=now + timedelta(days=14, hours=14),
              location="Корпус ИУ, ауд. 501",
              capacity=30, taken_seats=0, registration_open=True,
              category_id=categories[4].id, organizer_id=organizers[1].id),

        # 4. Прошедшее, закрытое
        Event(title="Карьерный день",
              description="Встреча с представителями IT-компаний.",
              start_at=now - timedelta(days=5, hours=-9),
              end_at=now - timedelta(days=5, hours=-13),
              location="Актовый зал",
              capacity=200, taken_seats=150, registration_open=False,
              category_id=categories[4].id, organizer_id=organizers[1].id),

        # 5. ПОЛНОЕ → тест «мест нет» (409)
        Event(title="Мастер-класс по Docker",
              description="Практикум: собираем и деплоим FastAPI-приложение.",
              start_at=now + timedelta(days=5, hours=15),
              end_at=now + timedelta(days=5, hours=17),
              location="А-401",
              capacity=20, taken_seats=20, registration_open=True,
              category_id=categories[1].id, organizer_id=organizers[0].id),

        # 6. Закрытая регистрация → тест «событие закрыто» (403)
        Event(title="Контрольная по матанализу",
              description="Пересдача для должников. Список — у старосты.",
              start_at=now + timedelta(days=10, hours=10),
              end_at=now + timedelta(days=10, hours=12),
              location="А-301",
              capacity=40, taken_seats=0, registration_open=False,
              category_id=categories[2].id, organizer_id=organizers[1].id),
    ]
    db.add_all(events)
    db.flush()
    return events


def seed_registrations(db, events, students):
    now = datetime.now()
    registrations = [
        # events[0] Хакатон
        Registration(event_id=events[0].id, user_id=students[0].id,
                     status="pending"),
        Registration(event_id=events[0].id, user_id=students[1].id,
                     status="confirmed"),
        # events[1] Лекция
        Registration(event_id=events[1].id, user_id=students[0].id,
                     status="confirmed"),
        Registration(event_id=events[1].id, user_id=students[2].id,
                     status="pending"),
        # events[2] Контест — отменённая
        Registration(event_id=events[2].id, user_id=students[3].id,
                     status="cancelled",
                     cancelled_at=now - timedelta(days=1),
                     cancel_reason="Передумал"),
        Registration(event_id=events[2].id, user_id=students[4].id,
                     status="pending"),
    ]
    db.add_all(registrations)

    # Синхронизируем taken_seats с реальными активными заявками
    events[0].taken_seats = 2   # pending + confirmed
    events[1].taken_seats = 2   # confirmed + pending
    events[2].taken_seats = 1   # pending (cancelled не считается)

    db.flush()
    return registrations


def seed_schedules(db, groups):
    """Пары на 2 недели вперёд для группы ИУ7-45Б (по п. 2.2.2 ТЗ)."""
    now = datetime.now()
    schedules = []

    subjects_iu7 = [
        ("Математический анализ", "Проф. Иванов А.А.",  "А-301", "лекция",  9, 0, 10, 30),
        ("Программирование",       "Доц. Петров Б.Б.",   "А-302", "семинар", 10, 45, 12, 15),
        ("Физика",                 "Проф. Сидоров В.В.", "Б-204", "лекция",  13, 0, 14, 30),
        ("Базы данных",            "Доц. Кузнецова Е.Е.","А-401", "лаб",     14, 45, 16, 15),
        ("Английский язык",        "Ст. преп. Смит Дж.", "В-105", "семинар", 16, 30, 18, 0),
    ]

    for day_offset in range(14):
        day = now + timedelta(days=day_offset)
        if day.weekday() >= 5:      # пропускаем выходные
            continue
        for i, (subj, teacher, room, ltype, h1, m1, h2, m2) in enumerate(subjects_iu7[:3]):
            if (day_offset + i) % 2 == 0:
                schedules.append(Schedule(
                    group_id=groups[0].id,
                    subject=subj, teacher=teacher, room=room, lesson_type=ltype,
                    start_at=day.replace(hour=h1, minute=m1, second=0, microsecond=0),
                    end_at=day.replace(hour=h2, minute=m2, second=0, microsecond=0),
                ))
    db.add_all(schedules)
    db.flush()
    return schedules


def seed_debts(db, students):
    now = datetime.now()
    debts = [
        Debt(user_id=students[0].id, subject="Физика",
             teacher="Проф. Сидоров В.В.",
             deadline=now + timedelta(days=10), status="active"),
        Debt(user_id=students[1].id, subject="История",
             teacher="Доц. Кузнецова Е.Е.",
             deadline=now + timedelta(days=5), status="active"),
        Debt(user_id=students[2].id, subject="Математический анализ",
             teacher="Проф. Иванов А.А.",
             deadline=now + timedelta(days=15), status="active"),
        # Уже сдал — для проверки фильтра status="active"
        Debt(user_id=students[0].id, subject="Английский язык",
             teacher="Ст. преп. Смит Дж.",
             deadline=now - timedelta(days=3), status="closed"),
    ]
    db.add_all(debts)
    db.flush()
    return debts


def seed_retakes(db, debts):
    now = datetime.now()
    retakes = [
        Retake(debt_id=debts[0].id,
               scheduled_at=now + timedelta(days=7, hours=14),
               room="Б-204", examiner="Проф. Сидоров В.В."),
        Retake(debt_id=debts[1].id,
               scheduled_at=now + timedelta(days=3, hours=10),
               room="А-105", examiner="Доц. Кузнецова Е.Е."),
        Retake(debt_id=debts[2].id,
               scheduled_at=now + timedelta(days=12, hours=15),
               room="А-301", examiner="Проф. Иванов А.А."),
    ]
    db.add_all(retakes)
    db.flush()
    return retakes


def seed_news(db, admin):
    news = [
        News(title="Открытие нового семестра",
             content="Дорогие студенты! Поздравляем с началом нового семестра. "
                     "Расписание пар уже доступно в календаре.",
             image_url="/static/news/semester.jpg",
             author_id=admin.id),
        News(title="Результаты хакатона ИУ7",
             content="Команда 'Async Masters' заняла первое место. "
                     "Поздравляем победителей!",
             image_url="/static/news/hackathon.jpg",
             author_id=admin.id),
        News(title="Стипендия: приём заявок",
             content="До 15 декабря принимаются заявки на повышенную стипендию.",
             image_url=None,
             author_id=admin.id),
    ]
    db.add_all(news)
    db.flush()
    return news


def seed_notifications(db, organizers, students, events):
    notifications = [
        # Организатору — новая заявка (триггер UC4 → UC8)
        Notification(user_id=organizers[0].id, event_id=events[0].id,
                     type="registration",
                     message="Новая заявка на «Хакатон ИУ7 2026» от Иванова И.И.",
                     is_read=False),
        # Студенту — подтверждение (триггер UC5b → UC8)
        Notification(user_id=students[1].id, event_id=events[0].id,
                     type="registration",
                     message="Ваша заявка на «Хакатон ИУ7 2026» подтверждена!",
                     is_read=False),
        # Студенту — напоминание о дедлайне (триггер UC3 → UC8)
        Notification(user_id=students[0].id, event_id=None,
                     type="debt",
                     message="Приближается дедлайн по долгу «Физика» (10 дней).",
                     is_read=False),
    ]
    db.add_all(notifications)
    db.flush()
    return notifications


# ────────────────────────────────────────────────────────────
#  MAIN
# ────────────────────────────────────────────────────────────
def main():
    reset = "--reset" in sys.argv

    db = Session()
    try:
        if reset:
            reset_database(db)

        # Идемпотентность: если роли уже есть — не сеем повторно
        existing = db.execute(select(Role)).first()
        if existing is not None and not reset:
            print("ℹ️  БД уже содержит данные. Используй `python seed.py --reset`.")
            return

        print("🌱 Сею данные...")

        roles = seed_roles(db)
        groups = seed_groups(db)
        students, organizers, admin = seed_users(db, roles, groups)
        categories = seed_categories(db)
        events = seed_events(db, organizers, categories)
        registrations = seed_registrations(db, events, students)
        schedules = seed_schedules(db, groups)
        debts = seed_debts(db, students)
        retakes = seed_retakes(db, debts)
        news = seed_news(db, admin)
        notifications = seed_notifications(db, organizers, students, events)

        db.commit()

        print("✅ Готово!")
        print(f"   Роли:         {len(roles)}")
        print(f"   Группы:       {len(groups)}")
        print(f"   Пользователи: {len(students) + len(organizers) + 1}")
        print(f"   Категории:    {len(categories)}")
        print(f"   События:      {len(events)}")
        print(f"   Регистрации:  {len(registrations)}")
        print(f"   Пары:         {len(schedules)}")
        print(f"   Долги:        {len(debts)}")
        print(f"   Пересдачи:    {len(retakes)}")
        print(f"   Новости:      {len(news)}")
        print(f"   Уведомления:  {len(notifications)}")
        print()
        print(f"🔑 Тестовые аккаунты (пароль у всех: {DEMO_PASSWORD}):")
        print("   student:    ivanov@bmstu.ru")
        print("   student2:   petrov@bmstu.ru")
        print("   student3:   sidorova@bmstu.ru")
        print("   student4:   kuznetsov@bmstu.ru   (без phone/tg — тест UC4a)")
        print("   student5:   morozova@bmstu.ru")
        print("   organizer:  smirnov@bmstu.ru")
        print("   organizer2: volkova@bmstu.ru")
        print("   admin:      admin@bmstu.ru")

    except Exception as e:
        db.rollback()
        print(f"❌ Ошибка: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()