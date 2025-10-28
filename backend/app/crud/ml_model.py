"""
ML Model CRUD operations
"""
from typing import Optional, List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.ml_model import MLModel, TrainingJob, TrainingHistory
from app.schemas.ml_model import MLModelCreate


class CRUDMLModel(CRUDBase[MLModel, MLModelCreate, None]):
    """CRUD operations for MLModel"""

    def get_by_type(
        self,
        db: Session,
        *,
        model_type: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[MLModel]:
        """Get models by type"""
        return (
            db.query(MLModel)
            .filter(MLModel.model_type == model_type)
            .order_by(MLModel.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_status(
        self,
        db: Session,
        *,
        status: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[MLModel]:
        """Get models by status"""
        return (
            db.query(MLModel)
            .filter(MLModel.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )


class CRUDTrainingJob(CRUDBase[TrainingJob, None, None]):
    """CRUD operations for TrainingJob"""

    def get_by_status(
        self,
        db: Session,
        *,
        status: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[TrainingJob]:
        """Get training jobs by status"""
        return (
            db.query(TrainingJob)
            .filter(TrainingJob.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_model(self, db: Session, *, model_id: str) -> Optional[TrainingJob]:
        """Get training job by model ID"""
        return db.query(TrainingJob).filter(TrainingJob.model_id == model_id).first()


class CRUDTrainingHistory(CRUDBase[TrainingHistory, None, None]):
    """CRUD operations for TrainingHistory"""

    def get_by_job(
        self,
        db: Session,
        *,
        training_job_id: str
    ) -> List[TrainingHistory]:
        """Get training history for a job"""
        return (
            db.query(TrainingHistory)
            .filter(TrainingHistory.training_job_id == training_job_id)
            .order_by(TrainingHistory.iteration)
            .all()
        )


# Create instances
ml_model = CRUDMLModel(MLModel)
training_job = CRUDTrainingJob(TrainingJob)
training_history = CRUDTrainingHistory(TrainingHistory)
