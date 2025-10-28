"""
PubChem Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Conversion Schemas
class InChiKeyConversionRequest(BaseModel):
    """Request for batch InChiKey to SMILES conversion"""
    dataset_id: str = Field(..., description="Dataset ID containing InChiKeys")
    inchikey_column: str = Field(..., description="Column name containing InChiKey values")
    create_compounds: bool = Field(default=True, description="Create compound entries")


class BatchConversionJobResponse(BaseModel):
    """Response when creating batch conversion job"""
    batch_job_id: str
    status: str
    total_count: Optional[int] = None

    class Config:
        from_attributes = True


class BatchConversionStatusResponse(BaseModel):
    """Batch conversion job status"""
    id: str
    status: str
    progress: int = Field(ge=0, le=100)
    total_count: Optional[int] = None
    success_count: int
    failed_count: int
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    estimated_completion: Optional[datetime] = None

    class Config:
        from_attributes = True


class ConversionResultItem(BaseModel):
    """Single conversion result"""
    inchikey: str
    smiles: Optional[str] = None
    compound_id: Optional[str] = None
    success: bool
    error_message: Optional[str] = None


class BatchConversionResultsResponse(BaseModel):
    """Batch conversion results"""
    batch_job_id: str
    status: str
    total_count: int
    success_count: int
    failed_count: int
    results: List[ConversionResultItem]
    failed_entries: List[ConversionResultItem]


# Boiling Point
class BoilingPointRequest(BaseModel):
    """Request for boiling point"""
    smiles: str = Field(..., description="SMILES notation")


class BoilingPointResponse(BaseModel):
    """Boiling point response"""
    smiles: str
    boiling_point: Optional[float] = None
    source: str = Field(description="Source: pubchem, predicted, not_found")
    confidence: float = Field(ge=0.0, le=1.0, description="Prediction confidence")
    pubchem_cid: Optional[int] = None


# Molecular Drawing
class MoleculeDrawRequest(BaseModel):
    """Request for batch molecular drawing"""
    dataset_id: str = Field(..., description="Dataset ID containing SMILES")
    smiles_column: str = Field(..., description="Column name containing SMILES")
    format: str = Field(default="png", description="Image format: png or svg")
    size: int = Field(default=300, ge=100, le=1000, description="Image size in pixels")


class MoleculeDrawJobResponse(BaseModel):
    """Response when creating molecule draw job"""
    batch_job_id: str
    status: str
    total_count: Optional[int] = None


class MoleculeDrawStatusResponse(BaseModel):
    """Molecule drawing job status"""
    id: str
    status: str
    progress: int = Field(ge=0, le=100)
    total_count: Optional[int] = None
    completed_count: int
    image_paths: List[str] = []
