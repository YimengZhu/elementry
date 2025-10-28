"""
Dataset-related database models
"""
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey, Index, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base


class Dataset(Base):
    """
    Dataset metadata table
    Stores information about uploaded datasets
    """
    __tablename__ = "datasets"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    data_type = Column(String(50), nullable=True)  # 'gc_gc', 'smiles', 'inchikey', 'custom'
    row_count = Column(Integer, default=0)
    column_count = Column(Integer, default=0)
    columns = Column(JSON, nullable=True)  # MySQL JSON type for flexible column storage
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    rows = relationship("DatasetRow", back_populates="dataset", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_datasets_created', 'created_at'),
    )


class DatasetRow(Base):
    """
    Dataset rows table
    Stores actual data rows with flexible JSONB column
    """
    __tablename__ = "dataset_rows"

    id = Column(Integer, primary_key=True, autoincrement=True)
    dataset_id = Column(String(36), ForeignKey("datasets.id", ondelete="CASCADE"), nullable=False, index=True)
    row_index = Column(Integer, nullable=False)
    data = Column(JSON, nullable=False)  # Flexible storage: {"rt1": 1.23, "rt2": 4.56, ...}
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    dataset = relationship("Dataset", back_populates="rows")

    __table_args__ = (
        Index('idx_dataset_rows_dataset', 'dataset_id'),
    )
