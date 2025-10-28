"""
API v1 Router
"""
from fastapi import APIRouter

from app.api.v1 import datasets, ml_models, analysis, pubchem

api_router = APIRouter()

# Include all routers
api_router.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
api_router.include_router(ml_models.router, prefix="/ml-models", tags=["ml-models"])
api_router.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
api_router.include_router(pubchem.router, prefix="/pubchem", tags=["pubchem"])
