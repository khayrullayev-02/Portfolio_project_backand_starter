from sqlmodel import SQLModel, create_engine, Session
from app.config import settings

# =========================
# Engine yaratish
# =========================
engine = create_engine(settings.DATABASE_URL, echo=True)

# =========================
# Bazani yaratish va jadval qo'shish
# =========================
def create_db_and_tables():
    from .models import Project, User
    SQLModel.metadata.create_all(engine)

# =========================
# Sessiya olish uchun yordamchi
# =========================
def get_session():
    with Session(engine) as session:
        yield session
