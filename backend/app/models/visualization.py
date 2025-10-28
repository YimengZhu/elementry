"""
Visualization and Report database models
"""
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Index, JSON, LargeBinary, ARRAY
from sqlalchemy.sql import func
import uuid

from app.db.database import Base


class Visualization(Base):
    """
    Store generated charts and images
    """
    __tablename__ = "visualizations"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    related_job_id = Column(String(36), nullable=True, index=True)  # analysis_job_id or training_job_id
    viz_type = Column(String(50), nullable=True)  # 'confusion_matrix', '2d_structure', 'carbon_distribution', etc.
    format = Column(String(10), nullable=True)  # 'png', 'svg', 'pdf'
    image_data = Column(LargeBinary, nullable=True)  # Store image binary
    image_url = Column(Text, nullable=True)  # Or S3/MinIO URL
    metadata = Column(JSON, nullable=True)  # Chart parameters, labels, etc.
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        Index('idx_viz_job', 'related_job_id'),
    )


class Report(Base):
    """
    Store generated analysis reports
    """
    __tablename__ = "reports"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    report_type = Column(String(50), nullable=True, index=True)  # 'analysis', 'training', 'comparison'
    title = Column(String(255), nullable=True)
    content = Column(JSON, nullable=True)  # Structured report data
    pdf_data = Column(LargeBinary, nullable=True)  # Generated PDF
    # For SQLite, we'll use Text to store comma-separated job IDs
    # For PostgreSQL, this would be ARRAY(String)
    related_jobs = Column(Text, nullable=True)  # Store as comma-separated string
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        Index('idx_reports_type', 'report_type'),
    )
