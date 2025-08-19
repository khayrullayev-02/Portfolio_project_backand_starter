from sqlmodel import SQLModel, Field
from sqlalchemy import Column, JSON
from typing import Optional, List
from datetime import datetime

# =========================
# Project asosiy bazaviy model
# =========================
class ProjectBase(SQLModel):
    name: str = Field(index=True)
    description: str
    image_url: str
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    technologies: List[str] = Field(sa_column=Column(JSON))  # JSON ustun
    created_at: datetime = Field(default_factory=datetime.utcnow)

# =========================
# Project jadvali
# =========================
class Project(ProjectBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

# =========================
# Project yaratish uchun schema
# =========================
class ProjectCreate(ProjectBase):
    pass

# =========================
# Projectni o‘qish uchun schema
# =========================
class ProjectRead(ProjectBase):
    id: int
    created_at: datetime

# =========================
# Foydalanuvchi jadvali
# =========================
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    hashed_password: str

# =========================
# Foydalanuvchi yaratish uchun schema
# =========================
class UserCreate(SQLModel):
    username: str
    password: str

# =========================
# Token modeli
# =========================
class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
