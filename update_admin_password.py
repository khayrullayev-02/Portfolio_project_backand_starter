# update_admin_password.py
from passlib.context import CryptContext
from sqlmodel import Session, select
from app.models import User
from app.database import engine
from app.config import settings

# Parolni hash qilish uchun context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# .env fayldagi ADMIN_USERNAME va ADMIN_PASSWORD ni ishlatamiz
username = settings.ADMIN_USERNAME
new_password = settings.ADMIN_PASSWORD
hashed = pwd_context.hash(new_password)

with Session(engine) as session:
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    
    if user:
        user.hashed_password = hashed
        session.add(user)
        session.commit()
        print(f"Superuser '{username}' paroli yangilandi.")
    else:
        # Agar foydalanuvchi mavjud bo‘lmasa, yangi yaratamiz
        user = User(username=username, hashed_password=hashed)
        session.add(user)
        session.commit()
        print(f"Superuser '{username}' yaratildi.")
