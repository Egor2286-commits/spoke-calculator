from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# SQLite (можно заменить на PostgreSQL, если нужно)
DATABASE_URL = "sqlite:///./spokes.db"

# Создание движка SQLAlchemy
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Конфигурация сессий
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс моделей
Base = declarative_base()


def get_db() -> Session:
    """Зависимость для получения сессии БД"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Создание таблиц при старте приложения"""
    import app.db.models as models
    Base.metadata.create_all(bind=engine)
