from sqlmodel import Session, select
from app.models import User
from app.database import engine
from app.config import settings
from passlib.context import CryptContext

# Parolni hash qilish uchun
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_superuser():
    username = settings.ADMIN_USERNAME
    password = settings.ADMIN_PASSWORD

    hashed_password = pwd_context.hash(password)

    with Session(engine) as session:
        # Tekshirish: superuser mavjudmi
        statement = select(User).where(User.username == username)
        existing_user = session.exec(statement).first()
        if existing_user:
            print(f"Superuser '{username}' allaqachon mavjud.")
            return

        # Yangi superuser yaratish
        user = User(username=username, hashed_password=hashed_password)
        session.add(user)
        session.commit()
        session.refresh(user)
        print(f"Superuser '{username}' muvaffaqiyatli yaratildi.")

if __name__ == "__main__":
    create_superuser()
