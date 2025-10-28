"""
Analysis Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


# Analysis Job Schemas
class AnalysisConfig(BaseModel):
    """Generic analysis configuration"""
    save_predictions: bool = Field(default=True, description="Save predictions to database")
    confidence_threshold: Optional[float] = Field(default=None, ge=0.0, le=1.0, description="Confidence threshold")
    generate_visualization: bool = Field(default=True, description="Generate visualization")
    output_format: List[str] = Field(default=["json"], description="Output formats: json, csv")


class ModelAnalysisRequest(BaseModel):
    """Request for model-based analysis"""
    dataset_id: str = Field(..., description="Dataset ID to analyze")
    model_id: str = Field(..., description="Model ID to use")
    config: Optional[AnalysisConfig] = Field(default_factory=AnalysisConfig)


class BrightgeoAnalysisRequest(BaseModel):
    """Request for Brightgeo analysis"""
    dataset_id: str = Field(..., description="Dataset ID to analyze")
    config: Optional[Dict[str, Any]] = Field(default_factory=dict)


class CarbonAnalysisRequest(BaseModel):
    """Request for carbon number analysis"""
    dataset_id: str = Field(..., description="Dataset ID to analyze")
    config: Optional[Dict[str, Any]] = Field(default_factory=dict)


class AnalysisJobResponse(BaseModel):
    """Response when creating an analysis job"""
    analysis_job_id: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class AnalysisStatusResponse(BaseModel):
    """Analysis job status"""
    id: str
    job_type: str
    status: str
    progress: int = Field(ge=0, le=100)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None

    class Config:
        from_attributes = True


class AnalysisResultItem(BaseModel):
    """Single analysis result"""
    row_index: Optional[int] = None
    input_data: Optional[Dict[str, Any]] = None
    predictions: Optional[Dict[str, Any]] = None
    confidence_scores: Optional[Dict[str, float]] = None


class VisualizationInfo(BaseModel):
    """Visualization metadata"""
    id: str
    viz_type: str
    url: str


class AnalysisResultsResponse(BaseModel):
    """Complete analysis results"""
    job_id: str
    job_type: str
    status: str
    result_summary: Optional[Dict[str, Any]] = None
    results: List[AnalysisResultItem]
    visualizations: List[VisualizationInfo] = []
    total_results: int


# Brightgeo specific
class BrightgeoResultItem(BaseModel):
    """Brightgeo analysis result"""
    retention_time_1: Optional[float] = None
    retention_time_2: Optional[float] = None
    intensity: Optional[float] = None
    identified_compound: Optional[str] = None
    similarity_score: Optional[float] = None
    match_quality: Optional[str] = None


# Carbon analysis specific
class CarbonDistributionItem(BaseModel):
    """Carbon number distribution item"""
    carbon_number: int
    compound_count: int
    percentage: float
    avg_intensity: Optional[float] = None
