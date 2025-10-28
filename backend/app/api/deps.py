"""
API dependencies

Common dependencies used across API endpoints
"""
from typing import Generator
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.config import settings


def get_database() -> Generator:
    """
    Dependency to get database session

    Usage:
        @app.get("/items/")
        def read_items(db: Session = Depends(get_database)):
            return db.query(Item).all()
    """
    try:
        db = next(get_db())
        yield db
    finally:
        db.close()


# Pagination dependency
class PaginationParams:
    """
    Pagination parameters dependency

    Usage:
        @app.get("/items/")
        def read_items(pagination: PaginationParams = Depends()):
            skip = (pagination.page - 1) * pagination.page_size
            limit = pagination.page_size
    """
    def __init__(
        self,
        page: int = 1,
        page_size: int = settings.DEFAULT_PAGE_SIZE
    ):
        if page < 1:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Page must be >= 1"
            )
        if page_size < 1 or page_size > settings.MAX_PAGE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Page size must be between 1 and {settings.MAX_PAGE_SIZE}"
            )
        self.page = page
        self.page_size = page_size

    @property
    def skip(self) -> int:
        """Calculate offset"""
        return (self.page - 1) * self.page_size

    @property
    def limit(self) -> int:
        """Get limit"""
        return self.page_size


# Future: Authentication dependency
# def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
#     """Get current authenticated user"""
#     pass
