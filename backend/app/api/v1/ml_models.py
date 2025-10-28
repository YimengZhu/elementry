"""
ML Model API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_database, PaginationParams
from app.crud import ml_model as ml_model_crud
from app.schemas.ml_model import (
    TrainingRequest,
    TrainingJobResponse,
    TrainingStatusResponse,
    TrainingHistoryResponse,
    MLModelResponse,
    PredictionRequest,
)
from app.schemas.common import PaginatedResponse
from app.schemas.analysis import AnalysisJobResponse

router = APIRouter()


@router.post("/train", response_model=TrainingJobResponse, status_code=status.HTTP_202_ACCEPTED)
def start_training(
    request: TrainingRequest,
    db: Session = Depends(get_database)
):
    """
    Start model training job

    TODO: Implement training job creation
    - Create training_job record
    - Queue Celery task for training
    - Return job ID
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Model training not implemented yet"
    )


@router.get("/training/{job_id}/status", response_model=TrainingStatusResponse)
def get_training_status(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get training job status
    """
    job = ml_model_crud.training_job.get(db, id=job_id)
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Training job {job_id} not found"
        )
    return job


@router.get("/training/{job_id}/history", response_model=TrainingHistoryResponse)
def get_training_history(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get training metrics history

    TODO: Implement history retrieval
    - Get all training_history records for job
    - Find best iteration
    - Return formatted response
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Training history not implemented yet"
    )


@router.get("", response_model=PaginatedResponse[MLModelResponse])
def list_models(
    pagination: PaginationParams = Depends(),
    model_type: str = None,
    db: Session = Depends(get_database)
):
    """
    List trained models
    """
    if model_type:
        models = ml_model_crud.ml_model.get_by_type(
            db,
            model_type=model_type,
            skip=pagination.skip,
            limit=pagination.limit
        )
    else:
        models = ml_model_crud.ml_model.get_multi(
            db,
            skip=pagination.skip,
            limit=pagination.limit
        )

    total = ml_model_crud.ml_model.get_count(db)

    return {
        "total": total,
        "page": pagination.page,
        "page_size": pagination.page_size,
        "data": models
    }


@router.get("/{model_id}", response_model=MLModelResponse)
def get_model(
    model_id: str,
    db: Session = Depends(get_database)
):
    """
    Get model details
    """
    model = ml_model_crud.ml_model.get(db, id=model_id)
    if not model:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Model {model_id} not found"
        )
    return model


@router.delete("/{model_id}")
def delete_model(
    model_id: str,
    db: Session = Depends(get_database)
):
    """
    Delete model
    """
    model = ml_model_crud.ml_model.delete(db, id=model_id)
    if not model:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Model {model_id} not found"
        )
    return {"status": "success", "message": f"Model {model_id} deleted"}


@router.post("/{model_id}/predict", response_model=AnalysisJobResponse, status_code=status.HTTP_202_ACCEPTED)
def predict_with_model(
    model_id: str,
    request: PredictionRequest,
    db: Session = Depends(get_database)
):
    """
    Make predictions using trained model

    TODO: Implement prediction job creation
    - Create analysis_job
    - Queue Celery task
    - Return job ID
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Prediction not implemented yet"
    )
