"""
PubChem CRUD operations
"""
from typing import Optional, List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.pubchem import PubChemQuery, BatchConversionJob, ConversionResult


class CRUDPubChemQuery(CRUDBase[PubChemQuery, None, None]):
    """CRUD operations for PubChemQuery (cache)"""

    def get_cached(
        self,
        db: Session,
        *,
        query_type: str,
        query_input: str
    ) -> Optional[PubChemQuery]:
        """Get cached query"""
        return (
            db.query(PubChemQuery)
            .filter(
                PubChemQuery.query_type == query_type,
                PubChemQuery.query_input == query_input,
                PubChemQuery.success == True
            )
            .first()
        )


class CRUDBatchConversionJob(CRUDBase[BatchConversionJob, None, None]):
    """CRUD operations for BatchConversionJob"""

    def get_by_status(
        self,
        db: Session,
        *,
        status: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[BatchConversionJob]:
        """Get batch jobs by status"""
        return (
            db.query(BatchConversionJob)
            .filter(BatchConversionJob.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )


class CRUDConversionResult(CRUDBase[ConversionResult, None, None]):
    """CRUD operations for ConversionResult"""

    def get_by_batch(
        self,
        db: Session,
        *,
        batch_job_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[ConversionResult]:
        """Get conversion results for a batch job"""
        return (
            db.query(ConversionResult)
            .filter(ConversionResult.batch_job_id == batch_job_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_failed_by_batch(
        self,
        db: Session,
        *,
        batch_job_id: str
    ) -> List[ConversionResult]:
        """Get failed conversion results"""
        return (
            db.query(ConversionResult)
            .filter(
                ConversionResult.batch_job_id == batch_job_id,
                ConversionResult.success == False
            )
            .all()
        )


# Create instances
pubchem_query = CRUDPubChemQuery(PubChemQuery)
batch_conversion_job = CRUDBatchConversionJob(BatchConversionJob)
conversion_result = CRUDConversionResult(ConversionResult)
