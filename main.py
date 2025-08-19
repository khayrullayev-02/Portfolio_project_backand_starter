from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from datetime import timedelta
from passlib.context import CryptContext

from app.database import engine, create_db_and_tables
from app.models import User, UserCreate, Token
from app.auth import create_access_token
from app.config import settings
from app.routers import projects, contact

app = FastAPI(
    title="Portfolio Backend API",
    version="1.0.0",
    description="Professional portfolio website backend with Project CRUD and JWT Auth.",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Frontend domeningizni yozing. Masalan: ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_session():
    with Session(engine) as session:
        yield session

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    with Session(engine) as session:
        user = session.exec(select(User).where(User.username == settings.ADMIN_USERNAME)).first()
        if not user:
            hashed_password = pwd_context.hash(settings.ADMIN_PASSWORD)
            new_user = User(username=settings.ADMIN_USERNAME, hashed_password=hashed_password)
            session.add(new_user)
            session.commit()
            print("Admin foydalanuvchisi yaratildi.")

@app.post("/token", response_model=Token, tags=["auth"])
def login_for_access_token(user_data: UserCreate, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.username == user_data.username)).first()
    if not user or not pwd_context.verify(user_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

app.include_router(projects.router)
app.include_router(contact.router)