"""
Compound database model
"""
from sqlalchemy import Column, String, Float, Integer, Text, DateTime, Index, JSON, LargeBinary
from sqlalchemy.sql import func
import uuid

from app.db.database import Base


class Compound(Base):
    """
    Chemical compound information
    Stores molecular data and structures
    """
    __tablename__ = "compounds"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=True)
    smiles = Column(Text, unique=True, nullable=False, index=True)
    inchikey = Column(String(27), unique=True, nullable=True, index=True)
    molecular_formula = Column(String(100), nullable=True)
    molecular_weight = Column(Float, nullable=True)
    boiling_point = Column(Float, nullable=True)
    boiling_point_source = Column(String(50), nullable=True)  # 'pubchem', 'predicted', 'manual'
    pubchem_cid = Column(Integer, nullable=True)
    structure_2d_svg = Column(Text, nullable=True)  # SVG as text
    structure_2d_png = Column(LargeBinary, nullable=True)  # PNG as binary
    carbon_number = Column(Integer, nullable=True, index=True)
    properties = Column(JSON, nullable=True)  # Additional properties
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        Index('idx_compounds_smiles', 'smiles'),
        Index('idx_compounds_inchikey', 'inchikey'),
        Index('idx_compounds_carbon', 'carbon_number'),
    )
