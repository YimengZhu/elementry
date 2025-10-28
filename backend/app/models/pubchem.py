"""
PubChem integration database models
"""
from sqlalchemy import Column, String, Integer, Boolean, Text, DateTime, ForeignKey, Index, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base


class PubChemQuery(Base):
    """
    Cache PubChem API queries
    """
    __tablename__ = "pubchem_queries"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    query_type = Column(String(50), nullable=False, index=True)  # 'inchikey_to_smiles', 'boiling_point', 'properties'
    query_input = Column(Text, nullable=False)  # InChiKey, CID, SMILES
    response_data = Column(JSON, nullable=True)  # Cached response
    pubchem_cid = Column(Integer, nullable=True)
    success = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    cached_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True, index=True)  # Cache expiration

    __table_args__ = (
        Index('idx_pubchem_type_input', 'query_type', 'query_input'),
        Index('idx_pubchem_expires', 'expires_at'),
    )


class BatchConversionJob(Base):
    """
    Track batch InChiKey to SMILES conversions
    """
    __tablename__ = "batch_conversion_jobs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    dataset_id = Column(String(36), ForeignKey("datasets.id"), nullable=True)
    inchikey_column = Column(String(255), nullable=True)
    status = Column(String(50), default='queued', index=True)  # 'queued', 'running', 'completed', 'failed', 'cancelled'
    progress = Column(Integer, default=0)  # 0-100
    total_count = Column(Integer, nullable=True)
    success_count = Column(Integer, default=0)
    failed_count = Column(Integer, default=0)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    results = relationship("ConversionResult", back_populates="batch_job", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_batch_conversion_status', 'status'),
    )


class ConversionResult(Base):
    """
    Store individual conversion results
    """
    __tablename__ = "conversion_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_job_id = Column(String(36), ForeignKey("batch_conversion_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    inchikey = Column(String(27), nullable=False, index=True)
    smiles = Column(Text, nullable=True)
    compound_id = Column(String(36), ForeignKey("compounds.id"), nullable=True)
    success = Column(Boolean, default=False)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    batch_job = relationship("BatchConversionJob", back_populates="results")

    __table_args__ = (
        Index('idx_conversion_batch', 'batch_job_id'),
        Index('idx_conversion_inchikey', 'inchikey'),
    )
