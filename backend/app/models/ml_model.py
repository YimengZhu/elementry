"""
ML Model related database models
"""
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey, Index, JSON, LargeBinary
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base


class MLModel(Base):
    """
    Trained ML models metadata and binary storage
    """
    __tablename__ = "ml_models"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    name = Column(String(255), nullable=False)
    model_type = Column(String(50), nullable=False, index=True)  # 'knn', 'random_forest', 'svm', etc.
    hyperparameters = Column(JSON, nullable=False)  # {"n_neighbors": 5, "weights": "uniform"}
    training_dataset_id = Column(String(36), ForeignKey("datasets.id"), nullable=True)
    model_binary = Column(LargeBinary, nullable=False)  # Pickled model
    model_size_bytes = Column(Integer, nullable=True)
    metrics = Column(JSON, nullable=True)  # {"accuracy": 0.95, "precision": 0.93, ...}
    confusion_matrix = Column(JSON, nullable=True)  # 2D array
    feature_importance = Column(JSON, nullable=True)
    training_config = Column(JSON, nullable=True)  # Full training configuration
    status = Column(String(50), default='training', index=True)  # 'training', 'completed', 'failed'
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    training_jobs = relationship("TrainingJob", back_populates="model")

    __table_args__ = (
        Index('idx_ml_models_type', 'model_type'),
        Index('idx_ml_models_status', 'status'),
    )


class TrainingJob(Base):
    """
    Track model training progress
    """
    __tablename__ = "training_jobs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    model_id = Column(String(36), ForeignKey("ml_models.id", ondelete="CASCADE"), nullable=True)
    dataset_id = Column(String(36), ForeignKey("datasets.id", ondelete="CASCADE"), nullable=False)
    status = Column(String(50), default='queued', index=True)  # 'queued', 'running', 'completed', 'failed', 'cancelled'
    progress = Column(Integer, default=0)  # 0-100
    current_step = Column(String(255), nullable=True)  # 'preprocessing', 'training k=5', 'evaluating'
    hyperparameter_config = Column(JSON, nullable=True)
    train_test_split = Column(Float, default=0.8)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    model = relationship("MLModel", back_populates="training_jobs")
    history = relationship("TrainingHistory", back_populates="training_job", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_training_jobs_status', 'status'),
    )


class TrainingHistory(Base):
    """
    Store training metrics over iterations
    """
    __tablename__ = "training_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    training_job_id = Column(String(36), ForeignKey("training_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    iteration = Column(Integer, nullable=False)
    hyperparameters = Column(JSON, nullable=False)  # Current hyperparameters being tested
    metrics = Column(JSON, nullable=False)  # Results for this iteration
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    training_job = relationship("TrainingJob", back_populates="history")

    __table_args__ = (
        Index('idx_training_history_job', 'training_job_id'),
    )
