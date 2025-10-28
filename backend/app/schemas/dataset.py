"""
Dataset Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


# Dataset Schemas
class DatasetBase(BaseModel):
    """Base dataset schema"""
    name: str = Field(..., min_length=1, max_length=255, description="Dataset name")
    description: Optional[str] = Field(default=None, description="Dataset description")


class DatasetCreate(DatasetBase):
    """Schema for creating a dataset"""
    data_type: Optional[str] = Field(default=None, description="Type of data: gc_gc, smiles, inchikey, custom")


class DatasetUpdate(BaseModel):
    """Schema for updating a dataset"""
    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = None


class DatasetResponse(DatasetBase):
    """Schema for dataset response"""
    id: str
    data_type: Optional[str] = None
    row_count: int
    column_count: int
    columns: Optional[Dict[str, str]] = None  # {"column_name": "type"}
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DatasetUploadResponse(DatasetResponse):
    """Schema for dataset upload response"""
    message: str = "Dataset uploaded successfully"


# Dataset Row Schemas
class DatasetRowCreate(BaseModel):
    """Schema for creating dataset rows"""
    rows: List[Dict[str, Any]] = Field(..., description="List of row data as dictionaries")


class DatasetRowResponse(BaseModel):
    """Schema for dataset row response"""
    row_index: int
    data: Dict[str, Any]


class DatasetDataResponse(BaseModel):
    """Schema for paginated dataset data"""
    total: int
    page: int
    page_size: int
    data: List[DatasetRowResponse]


# Dataset Statistics
class ColumnStatistics(BaseModel):
    """Statistics for a single column"""
    min: Optional[float] = None
    max: Optional[float] = None
    mean: Optional[float] = None
    std: Optional[float] = None
    count: Optional[int] = None


class DatasetStatistics(BaseModel):
    """Dataset statistics"""
    row_count: int
    column_statistics: Dict[str, ColumnStatistics]
