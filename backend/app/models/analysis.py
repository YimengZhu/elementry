"""
Analysis related database models
"""
from sqlalchemy import Column, String, Integer, Float, Text, DateTime, ForeignKey, Index, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base


class AnalysisJob(Base):
    """
    Track all analysis jobs
    """
    __tablename__ = "analysis_jobs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    job_type = Column(String(50), nullable=False, index=True)  # 'model_analysis', 'brightgeo', 'carbon_analysis', 'smiles_search'
    dataset_id = Column(String(36), ForeignKey("datasets.id", ondelete="CASCADE"), nullable=True)
    model_id = Column(String(36), ForeignKey("ml_models.id"), nullable=True)  # If model analysis
    config = Column(JSON, nullable=True)  # Analysis-specific configuration
    status = Column(String(50), default='queued', index=True)  # 'queued', 'running', 'completed', 'failed', 'cancelled'
    progress = Column(Integer, default=0)  # 0-100
    result_summary = Column(JSON, nullable=True)  # High-level results
    error_message = Column(Text, nullable=True)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    results = relationship("AnalysisResult", back_populates="analysis_job", cascade="all, delete-orphan")
    brightgeo_results = relationship("BrightgeoAnalysis", back_populates="analysis_job", cascade="all, delete-orphan")
    carbon_results = relationship("CarbonNumberAnalysis", back_populates="analysis_job", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_analysis_jobs_type', 'job_type'),
        Index('idx_analysis_jobs_status', 'status'),
    )


class AnalysisResult(Base):
    """
    Store detailed analysis results
    """
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    analysis_job_id = Column(String(36), ForeignKey("analysis_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    row_index = Column(Integer, nullable=True)
    input_data = Column(JSON, nullable=True)  # Original input row
    predictions = Column(JSON, nullable=True)  # Model predictions or analysis output
    confidence_scores = Column(JSON, nullable=True)
    features = Column(JSON, nullable=True)  # Extracted features
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    analysis_job = relationship("AnalysisJob", back_populates="results")

    __table_args__ = (
        Index('idx_analysis_results_job', 'analysis_job_id'),
    )


class BrightgeoAnalysis(Base):
    """
    Store Brightgeo-specific analysis results
    """
    __tablename__ = "brightgeo_analysis"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_job_id = Column(String(36), ForeignKey("analysis_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    dataset_id = Column(String(36), ForeignKey("datasets.id"), nullable=True)
    compound_id = Column(String(36), ForeignKey("compounds.id"), nullable=True, index=True)
    retention_time_1 = Column(Float, nullable=True)
    retention_time_2 = Column(Float, nullable=True)
    intensity = Column(Float, nullable=True)
    identified_compound = Column(String(255), nullable=True)
    similarity_score = Column(Float, nullable=True)
    match_quality = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    analysis_job = relationship("AnalysisJob", back_populates="brightgeo_results")

    __table_args__ = (
        Index('idx_brightgeo_job', 'analysis_job_id'),
        Index('idx_brightgeo_compound', 'compound_id'),
    )


class CarbonNumberAnalysis(Base):
    """
    Store carbon number distribution analysis
    """
    __tablename__ = "carbon_number_analysis"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    analysis_job_id = Column(String(36), ForeignKey("analysis_jobs.id", ondelete="CASCADE"), nullable=False, index=True)
    carbon_number = Column(Integer, nullable=False, index=True)
    compound_count = Column(Integer, nullable=True)
    percentage = Column(Float, nullable=True)
    avg_intensity = Column(Float, nullable=True)
    statistics = Column(JSON, nullable=True)  # {"mean": x, "std": y, "min": z, "max": w}
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    analysis_job = relationship("AnalysisJob", back_populates="carbon_results")

    __table_args__ = (
        Index('idx_carbon_analysis_job', 'analysis_job_id'),
        Index('idx_carbon_analysis_number', 'carbon_number'),
    )
