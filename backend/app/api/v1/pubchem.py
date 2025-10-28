"""
PubChem API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_database
from app.schemas.pubchem import (
    InChiKeyConversionRequest,
    BatchConversionJobResponse,
    BatchConversionStatusResponse,
    BatchConversionResultsResponse,
    BoilingPointRequest,
    BoilingPointResponse,
    MoleculeDrawRequest,
    MoleculeDrawJobResponse,
)

router = APIRouter()


@router.post("/inchikey-to-smiles", response_model=BatchConversionJobResponse, status_code=status.HTTP_202_ACCEPTED)
def convert_inchikeys_to_smiles(
    request: InChiKeyConversionRequest,
    db: Session = Depends(get_database)
):
    """
    Convert InChiKeys to SMILES (batch)

    TODO: Implement - create batch job, queue task
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Batch conversion not implemented yet"
    )


@router.get("/batch/{job_id}/status", response_model=BatchConversionStatusResponse)
def get_batch_conversion_status(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get batch conversion status

    TODO: Implement - query batch_conversion_jobs table
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Batch conversion status not implemented yet"
    )


@router.get("/batch/{job_id}/results", response_model=BatchConversionResultsResponse)
def get_batch_conversion_results(
    job_id: str,
    db: Session = Depends(get_database)
):
    """
    Get batch conversion results

    TODO: Implement - query conversion_results table
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Batch conversion results not implemented yet"
    )


@router.post("/boiling-point", response_model=BoilingPointResponse)
def get_boiling_point(
    request: BoilingPointRequest,
    db: Session = Depends(get_database)
):
    """
    Get or predict boiling point

    TODO: Implement - call PubChem API or predict
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Boiling point retrieval not implemented yet"
    )


@router.post("/draw-molecules", response_model=MoleculeDrawJobResponse, status_code=status.HTTP_202_ACCEPTED)
def draw_molecules(
    request: MoleculeDrawRequest,
    db: Session = Depends(get_database)
):
    """
    Generate 2D structures (batch)

    TODO: Implement - create batch job, queue task
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Molecule drawing not implemented yet"
    )
