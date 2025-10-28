"""
Compound Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class CompoundBase(BaseModel):
    """Base compound schema"""
    smiles: str = Field(..., description="SMILES notation")
    name: Optional[str] = Field(default=None, max_length=255, description="Compound name")
    inchikey: Optional[str] = Field(default=None, max_length=27, description="InChiKey")


class CompoundCreate(CompoundBase):
    """Schema for creating a compound"""
    molecular_formula: Optional[str] = None
    boiling_point: Optional[float] = None
    boiling_point_source: Optional[str] = Field(default=None, description="Source: pubchem, predicted, manual")
    pubchem_cid: Optional[int] = None
    properties: Optional[Dict[str, Any]] = None


class CompoundUpdate(BaseModel):
    """Schema for updating a compound"""
    name: Optional[str] = None
    boiling_point: Optional[float] = None
    boiling_point_source: Optional[str] = None
    properties: Optional[Dict[str, Any]] = None


class CompoundResponse(CompoundBase):
    """Schema for compound response"""
    id: str
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[float] = None
    boiling_point: Optional[float] = None
    boiling_point_source: Optional[str] = None
    pubchem_cid: Optional[int] = None
    carbon_number: Optional[int] = None
    properties: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class CompoundStructureRequest(BaseModel):
    """Request for generating molecule structure"""
    smiles: str
    format: str = Field(default="png", description="Image format: png or svg")
    size: int = Field(default=300, ge=100, le=1000, description="Image size in pixels")
