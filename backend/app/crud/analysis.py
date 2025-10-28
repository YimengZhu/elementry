"""
Analysis CRUD operations
"""
from typing import List
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.analysis import AnalysisJob, AnalysisResult, BrightgeoAnalysis, CarbonNumberAnalysis


class CRUDAnalysisJob(CRUDBase[AnalysisJob, None, None]):
    """CRUD operations for AnalysisJob"""

    def get_by_type(
        self,
        db: Session,
        *,
        job_type: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[AnalysisJob]:
        """Get analysis jobs by type"""
        return (
            db.query(AnalysisJob)
            .filter(AnalysisJob.job_type == job_type)
            .order_by(AnalysisJob.created_at.desc())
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
    ) -> List[AnalysisJob]:
        """Get analysis jobs by status"""
        return (
            db.query(AnalysisJob)
            .filter(AnalysisJob.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )


class CRUDAnalysisResult(CRUDBase[AnalysisResult, None, None]):
    """CRUD operations for AnalysisResult"""

    def get_by_job(
        self,
        db: Session,
        *,
        analysis_job_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[AnalysisResult]:
        """Get results for an analysis job"""
        return (
            db.query(AnalysisResult)
            .filter(AnalysisResult.analysis_job_id == analysis_job_id)
            .offset(skip)
            .limit(limit)
            .all()
        )


class CRUDBrightgeoAnalysis(CRUDBase[BrightgeoAnalysis, None, None]):
    """CRUD operations for BrightgeoAnalysis"""

    def get_by_job(
        self,
        db: Session,
        *,
        analysis_job_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[BrightgeoAnalysis]:
        """Get Brightgeo results for an analysis job"""
        return (
            db.query(BrightgeoAnalysis)
            .filter(BrightgeoAnalysis.analysis_job_id == analysis_job_id)
            .offset(skip)
            .limit(limit)
            .all()
        )


class CRUDCarbonNumberAnalysis(CRUDBase[CarbonNumberAnalysis, None, None]):
    """CRUD operations for CarbonNumberAnalysis"""

    def get_by_job(
        self,
        db: Session,
        *,
        analysis_job_id: str
    ) -> List[CarbonNumberAnalysis]:
        """Get carbon analysis results for an analysis job"""
        return (
            db.query(CarbonNumberAnalysis)
            .filter(CarbonNumberAnalysis.analysis_job_id == analysis_job_id)
            .order_by(CarbonNumberAnalysis.carbon_number)
            .all()
        )


# Create instances
analysis_job = CRUDAnalysisJob(AnalysisJob)
analysis_result = CRUDAnalysisResult(AnalysisResult)
brightgeo_analysis = CRUDBrightgeoAnalysis(BrightgeoAnalysis)
carbon_analysis = CRUDCarbonNumberAnalysis(CarbonNumberAnalysis)
