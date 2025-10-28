"""
ML Model Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


# ML Model Schemas
class MLModelBase(BaseModel):
    """Base ML model schema"""
    name: str = Field(..., min_length=1, max_length=255, description="Model name")
    model_type: str = Field(..., description="Model type: knn, random_forest, svm, neural_network")


class MLModelCreate(MLModelBase):
    """Schema for creating ML model (rarely used directly)"""
    hyperparameters: Dict[str, Any]
    training_dataset_id: Optional[str] = None


class MLModelResponse(MLModelBase):
    """Schema for ML model response"""
    id: str
    hyperparameters: Dict[str, Any]
    training_dataset_id: Optional[str] = None
    model_size_bytes: Optional[int] = None
    metrics: Optional[Dict[str, float]] = None
    confusion_matrix: Optional[List[List[int]]] = None
    feature_importance: Optional[Dict[str, float]] = None
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Training Job Schemas
class HyperparameterConfig(BaseModel):
    """Hyperparameter configuration"""
    n_neighbors_min: Optional[int] = Field(default=1, ge=1, description="Min k for KNN")
    n_neighbors_max: Optional[int] = Field(default=10, ge=1, description="Max k for KNN")
    weights: Optional[str] = Field(default="uniform", description="Weight function: uniform or distance")
    # Add more hyperparameters as needed


class TrainingConfig(BaseModel):
    """Training configuration"""
    train_test_split: float = Field(default=0.8, ge=0.1, le=0.9, description="Train/test split ratio")
    cross_validation_folds: int = Field(default=5, ge=2, le=10, description="Number of CV folds")
    evaluation_metrics: List[str] = Field(default=["accuracy", "precision", "recall", "f1"], description="Metrics to evaluate")


class TrainingRequest(BaseModel):
    """Request to start model training"""
    name: str = Field(..., description="Model name")
    model_type: str = Field(..., description="Model type: knn, random_forest, svm")
    dataset_id: str = Field(..., description="Dataset ID to train on")
    hyperparameters: HyperparameterConfig
    training_config: TrainingConfig = Field(default_factory=TrainingConfig)
    feature_columns: List[str] = Field(..., description="Columns to use as features")
    target_column: str = Field(..., description="Target column name")


class TrainingJobResponse(BaseModel):
    """Response for training job"""
    training_job_id: str
    model_id: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class TrainingStatusResponse(BaseModel):
    """Training job status"""
    id: str
    status: str
    progress: int = Field(ge=0, le=100)
    current_step: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None

    class Config:
        from_attributes = True


class TrainingHistoryItem(BaseModel):
    """Single training history iteration"""
    iteration: int
    hyperparameters: Dict[str, Any]
    metrics: Dict[str, float]


class TrainingHistoryResponse(BaseModel):
    """Training history"""
    job_id: str
    iterations: List[TrainingHistoryItem]
    best_iteration: Optional[int] = None
    best_metrics: Optional[Dict[str, float]] = None


# Prediction Schema
class PredictionRequest(BaseModel):
    """Request to make predictions"""
    dataset_id: str = Field(..., description="Dataset ID to make predictions on")
