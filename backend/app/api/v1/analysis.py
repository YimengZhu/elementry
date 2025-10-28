"""
Analysis API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_database
from app.schemas.analysis import (
    ModelAnalysisRequest,
    BrightgeoAnalysisRequest,
    CarbonAnalysisRequest,
    AnalysisJobResponse,
    AnalysisStatusResponse,
    AnalysisResultsResponse,
)

router = APIRouter()


@router.post("/model-analysis", response_model=AnalysisJobResponse, status_code=status.HTTP_202_ACCEPTED)
def run_model_analysis(
    request: ModelAnalysisRequest,
    db: Session = Depends(get_database)
):
    """
    Run model-based analysis

    TODO: Implement - create analysis job, queue task
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Model analysis not implemented yet"
    )


@router.post("/brightgeo", response_model=AnalysisJobResponse, status_code=status.HTTP_202_ACCEPTED)
def run_brightgeo_analysis(
    request: BrightgeoAnalysisRequest,
    db: Session = Depends(get_database)
):
    """
    Run Brightgeo analysis

    TODO: Implement - create analysis job, queue task
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Brightgeo analysis not implemented yet"
    )


@router.post("/carbon-number", response_model=AnalysisJobResponse, status_code=status.HTTP_202_ACCEPTED)
def run_carbon_analysis(
    request: CarbonAnalysisRequest,
    db: Session = Depends(get_database)
):
    """
    Run carbon number analysis

    TODO: Implement - create analysis job, queue task
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Carbon analysis not implemented yet"
    )


@router.get("/{job_id}/status", response_model=AnalysisStatusResponse)
def get_analysis_status(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get analysis job status

    TODO: Implement - query analysis_jobs table
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Analysis status not implemented yet"
    )


@router.get("/{job_id}/results", response_model=AnalysisResultsResponse)
def get_analysis_results(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get analysis results

    TODO: Implement - query analysis_results table, format response
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Analysis results not implemented yet"
    )
