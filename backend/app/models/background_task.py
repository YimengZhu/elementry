"""
Background task database model
"""
from sqlalchemy import Column, String, Integer, Text, DateTime, Index, JSON
from sqlalchemy.sql import func
import uuid

from app.db.database import Base


class BackgroundTask(Base):
    """
    Track all async/background tasks
    """
    __tablename__ = "background_tasks"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    task_type = Column(String(50), nullable=False, index=True)  # 'training', 'analysis', 'conversion', etc.
    task_id = Column(String(255), unique=True, nullable=True)  # Celery task ID
    status = Column(String(50), default='pending', index=True)  # 'pending', 'running', 'completed', 'failed', 'cancelled'
    progress = Column(Integer, default=0)  # 0-100
    result = Column(JSON, nullable=True)  # Task result
    error = Column(Text, nullable=True)  # Error message if failed
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        Index('idx_tasks_type', 'task_type'),
        Index('idx_tasks_status', 'status'),
    )
