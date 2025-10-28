"""
User database model (for future multi-user support)
"""
from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
import uuid

from app.db.database import Base


class User(Base):
    """
    User model for authentication and ownership
    """
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=True)  # bcrypt hashed
    is_active = Column(String(10), default='true')  # SQLite doesn't have boolean, use string
    is_superuser = Column(String(10), default='false')
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
