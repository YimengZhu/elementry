"""
Common Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Generic, TypeVar, List
from datetime import datetime

DataT = TypeVar('DataT')


class PaginationParams(BaseModel):
    """Pagination parameters"""
    page: int = Field(default=1, ge=1, description="Page number")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")


class PaginatedResponse(BaseModel, Generic[DataT]):
    """Generic paginated response"""
    total: int = Field(description="Total number of items")
    page: int = Field(description="Current page number")
    page_size: int = Field(description="Items per page")
    data: List[DataT] = Field(description="List of items")


class StatusResponse(BaseModel):
    """Generic status response"""
    status: str = Field(description="Status of operation")
    message: Optional[str] = Field(default=None, description="Optional message")


class TaskStatus(BaseModel):
    """Background task status"""
    id: str
    task_type: str
    status: str  # 'pending', 'running', 'completed', 'failed', 'cancelled'
    progress: int = Field(ge=0, le=100)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response"""
    status: str = "healthy"
    version: str
    database: str = "connected"
