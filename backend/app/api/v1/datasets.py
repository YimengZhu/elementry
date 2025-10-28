"""
Dataset API endpoints
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session

from app.api.deps import get_database, PaginationParams
from app.crud import dataset as dataset_crud, dataset_row as dataset_row_crud
from app.schemas.dataset import (
    DatasetCreate,
    DatasetUpdate,
    DatasetResponse,
    DatasetUploadResponse,
    DatasetDataResponse,
    DatasetStatistics,
    DatasetRowResponse,
    DatasetRowCreate,
)
from app.schemas.common import PaginatedResponse, StatusResponse

router = APIRouter()


@router.post("/upload", response_model=DatasetUploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_dataset(
    file: UploadFile = File(...),
    name: str = None,
    description: str = None,
    db: Session = Depends(get_database)
):
    """
    Upload and parse dataset file (CSV or Excel)

    TODO: Implement file upload logic
    - Save uploaded file temporarily
    - Parse file using dataset_service
    - Validate data
    - Store in database
    - Return dataset metadata
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Dataset upload not implemented yet. Implement in dataset_service."
    )


@router.get("", response_model=PaginatedResponse[DatasetResponse])
def list_datasets(
    pagination: PaginationParams = Depends(),
    data_type: str = None,
    db: Session = Depends(get_database)
):
    """
    List all datasets with pagination and filtering
    """
    # TODO: Add filtering by data_type
    datasets = dataset_crud.dataset.get_multi(
        db,
        skip=pagination.skip,
        limit=pagination.limit,
        order_by="created_at",
        order_desc=True
    )
    total = dataset_crud.dataset.get_count(db)

    return {
        "total": total,
        "page": pagination.page,
        "page_size": pagination.page_size,
        "data": datasets
    }


@router.get("/{dataset_id}", response_model=DatasetResponse)
def get_dataset(
    dataset_id: str,
    db: Session = Depends(get_database)
):
    """
    Get dataset metadata by ID
    """
    dataset = dataset_crud.dataset.get(db, id=dataset_id)
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset with id {dataset_id} not found"
        )
    return dataset


@router.get("/{dataset_id}/data", response_model=DatasetDataResponse)
def get_dataset_data(
    dataset_id: str,
    pagination: PaginationParams = Depends(),
    db: Session = Depends(get_database)
):
    """
    Get dataset rows with pagination
    """
    # Check if dataset exists
    dataset = dataset_crud.dataset.get(db, id=dataset_id)
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset with id {dataset_id} not found"
        )

    # Get rows
    rows = dataset_row_crud.dataset_row.get_by_dataset(
        db,
        dataset_id=dataset_id,
        skip=pagination.skip,
        limit=pagination.limit
    )

    total = dataset_row_crud.dataset_row.get_count_by_dataset(db, dataset_id=dataset_id)

    return {
        "total": total,
        "page": pagination.page,
        "page_size": pagination.page_size,
        "data": [{"row_index": row.row_index, "data": row.data} for row in rows]
    }


@router.put("/{dataset_id}", response_model=DatasetResponse)
def update_dataset(
    dataset_id: str,
    dataset_update: DatasetUpdate,
    db: Session = Depends(get_database)
):
    """
    Update dataset metadata
    """
    dataset = dataset_crud.dataset.get(db, id=dataset_id)
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset with id {dataset_id} not found"
        )

    updated_dataset = dataset_crud.dataset.update(
        db,
        db_obj=dataset,
        obj_in=dataset_update
    )
    return updated_dataset


@router.delete("/{dataset_id}", response_model=StatusResponse)
def delete_dataset(
    dataset_id: str,
    db: Session = Depends(get_database)
):
    """
    Delete dataset and all associated rows
    """
    dataset = dataset_crud.dataset.get(db, id=dataset_id)
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset with id {dataset_id} not found"
        )

    dataset_crud.dataset.delete(db, id=dataset_id)
    return {
        "status": "success",
        "message": f"Dataset {dataset_id} deleted successfully"
    }


@router.post("/{dataset_id}/rows", response_model=StatusResponse, status_code=status.HTTP_201_CREATED)
def add_rows_to_dataset(
    dataset_id: str,
    rows: DatasetRowCreate,
    db: Session = Depends(get_database)
):
    """
    Add rows to existing dataset
    """
    dataset = dataset_crud.dataset.get(db, id=dataset_id)
    if not dataset:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dataset with id {dataset_id} not found"
        )

    dataset_row_crud.dataset_row.add_rows_to_dataset(
        db,
        dataset_id=dataset_id,
        rows_data=rows.rows
    )

    return {
        "status": "success",
        "message": f"Added {len(rows.rows)} rows to dataset {dataset_id}"
    }


@router.get("/{dataset_id}/statistics", response_model=DatasetStatistics)
def get_dataset_statistics(
    dataset_id: str,
    db: Session = Depends(get_database)
):
    """
    Get statistical summary of dataset

    TODO: Implement statistics calculation
    - Calculate min, max, mean, std for numeric columns
    - Count for categorical columns
    - Return statistics
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Dataset statistics not implemented yet"
    )
