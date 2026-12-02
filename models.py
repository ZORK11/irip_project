from sqlalchemy import Boolean,Column,DateTime,ForeignKey,Integer,String,Text,UniqueConstraint,func
from sqlalchemy.orm import relationship

from database import Base


class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    name = Column(String(32), nullable=False, unique=True)  # student|organizer|admin


class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True)
    name = Column(String(32), nullable=False)
    faculty = Column(String(128))
    course = Column(Integer)

    users = relationship("User", back_populates="group")
    schedules = relationship("Schedule", back_populates="group")


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    fio = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    phone = Column(String(32))
    telegram = Column(String(64))
    password_hash = Column(String(255), nullable=False)
    email_verified = Column(Boolean, nullable=False, default=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    group_id = Column(Integer, ForeignKey("groups.id"))
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())

    role = relationship("Role")
    group = relationship("Group", back_populates="users")
    organized_events = relationship("Event", back_populates="organizer")
    registrations = relationship("Registration", back_populates="user")
    debts = relationship("Debt", back_populates="user")
    notifications = relationship("Notification", back_populates="user")


class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String(64), nullable=False)
    color = Column(String(16), default="#2563eb")

    events = relationship("Event", back_populates="category")


class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    start_at = Column(DateTime, nullable=False, index=True)
    end_at = Column(DateTime, nullable=False)
    location = Column(String(255))
    capacity = Column(Integer, nullable=False)
    taken_seats = Column(Integer, nullable=False, default=0)
    registration_open = Column(Boolean, nullable=False, default=True)
    category_id = Column(Integer, ForeignKey("categories.id"))
    organizer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    category = relationship("Category", back_populates="events")
    organizer = relationship("User", back_populates="organized_events")
    registrations = relationship("Registration", back_populates="event", cascade="all, delete-orphan")


class Registration(Base):
    __tablename__ = "registrations"
    __table_args__ = (
        UniqueConstraint("event_id", "user_id", name="uq_registration_event_user"),
    )
    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(16), nullable=False, default="pending")     # pending|confirmed|cancelled
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    cancelled_at = Column(DateTime)
    cancel_reason = Column(String(255))

    event = relationship("Event", back_populates="registrations")
    user = relationship("User", back_populates="registrations")


class Schedule(Base):
    __tablename__ = "schedules"
    id = Column(Integer, primary_key=True)
    group_id = Column(Integer, ForeignKey("groups.id"), nullable=False)
    subject = Column(String(255), nullable=False)
    teacher = Column(String(255))
    room = Column(String(64))
    lesson_type = Column(String(32))           # лекция|семинар|лаб
    start_at = Column(DateTime, nullable=False, index=True)
    end_at = Column(DateTime, nullable=False)

    group = relationship("Group", back_populates="schedules")


class Debt(Base):
    __tablename__ = "debts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    subject = Column(String(255), nullable=False)
    teacher = Column(String(255))
    deadline = Column(DateTime, nullable=False)
    status = Column(String(16), nullable=False, default="active")  # active|closed
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    user = relationship("User", back_populates="debts")
    retakes = relationship("Retake", back_populates="debt", cascade="all, delete-orphan")


class Retake(Base):
    __tablename__ = "retakes"
    id = Column(Integer, primary_key=True)
    debt_id = Column(Integer, ForeignKey("debts.id"), nullable=False)
    scheduled_at = Column(DateTime, nullable=False, index=True)
    room = Column(String(64))
    examiner = Column(String(255))

    debt = relationship("Debt", back_populates="retakes")


class News(Base):
    __tablename__ = "news"
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    image_url = Column(String(512))
    author_id = Column(Integer, ForeignKey("users.id"))
    published_at = Column(DateTime, nullable=False, server_default=func.now())

    author = relationship("User")


class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    event_id = Column(Integer, ForeignKey("events.id"))            # nullable — не только про события
    type = Column(String(32), nullable=False)                      # registration|event|debt
    message = Column(String(512), nullable=False)
    is_read = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    user = relationship("User", back_populates="notifications")
    event = relationship("Event")