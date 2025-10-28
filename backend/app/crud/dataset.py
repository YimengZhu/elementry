"""
Dataset CRUD operations
"""
from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.crud.base import CRUDBase
from app.models.dataset import Dataset, DatasetRow
from app.schemas.dataset import DatasetCreate, DatasetUpdate


class CRUDDataset(CRUDBase[Dataset, DatasetCreate, DatasetUpdate]):
    """CRUD operations for Dataset"""

    def get_by_name(self, db: Session, *, name: str, user_id: Optional[str] = None) -> Optional[Dataset]:
        """Get dataset by name"""
        query = db.query(Dataset).filter(Dataset.name == name)
        if user_id:
            query = query.filter(Dataset.user_id == user_id)
        return query.first()

    def get_user_datasets(
        self,
        db: Session,
        *,
        user_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[Dataset]:
        """Get all datasets for a user"""
        return (
            db.query(Dataset)
            .filter(Dataset.user_id == user_id)
            .order_by(Dataset.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create_with_rows(
        self,
        db: Session,
        *,
        obj_in: DatasetCreate,
        rows_data: List[Dict[str, Any]],
        columns: Dict[str, str],
        user_id: Optional[str] = None
    ) -> Dataset:
        """
        Create dataset with rows in a single transaction
        """
        # Create dataset
        dataset_data = obj_in.model_dump()
        dataset_data["row_count"] = len(rows_data)
        dataset_data["column_count"] = len(columns)
        dataset_data["columns"] = columns
        if user_id:
            dataset_data["user_id"] = user_id

        db_dataset = Dataset(**dataset_data)
        db.add(db_dataset)
        db.flush()  # Get the dataset ID without committing

        # Create rows
        if rows_data:
            dataset_rows = [
                DatasetRow(
                    dataset_id=db_dataset.id,
                    row_index=idx,
                    data=row
                )
                for idx, row in enumerate(rows_data)
            ]
            db.bulk_save_objects(dataset_rows)

        db.commit()
        db.refresh(db_dataset)
        return db_dataset


class CRUDDatasetRow(CRUDBase[DatasetRow, None, None]):
    """CRUD operations for DatasetRow"""

    def get_by_dataset(
        self,
        db: Session,
        *,
        dataset_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[DatasetRow]:
        """Get rows for a dataset"""
        return (
            db.query(DatasetRow)
            .filter(DatasetRow.dataset_id == dataset_id)
            .order_by(DatasetRow.row_index)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_count_by_dataset(self, db: Session, *, dataset_id: str) -> int:
        """Get row count for a dataset"""
        return db.query(DatasetRow).filter(DatasetRow.dataset_id == dataset_id).count()

    def add_rows_to_dataset(
        self,
        db: Session,
        *,
        dataset_id: str,
        rows_data: List[Dict[str, Any]]
    ) -> List[DatasetRow]:
        """Add rows to existing dataset"""
        # Get current max row_index
        max_index = db.query(func.max(DatasetRow.row_index)).filter(
            DatasetRow.dataset_id == dataset_id
        ).scalar() or -1

        # Create new rows
        dataset_rows = [
            DatasetRow(
                dataset_id=dataset_id,
                row_index=max_index + 1 + idx,
                data=row
            )
            for idx, row in enumerate(rows_data)
        ]
        db.bulk_save_objects(dataset_rows)
        db.commit()

        # Update dataset row count
        dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
        if dataset:
            dataset.row_count = db.query(DatasetRow).filter(
                DatasetRow.dataset_id == dataset_id
            ).count()
            db.commit()

        return dataset_rows


# Create instances
dataset = CRUDDataset(Dataset)
dataset_row = CRUDDatasetRow(DatasetRow)
