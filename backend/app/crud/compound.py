"""
Compound CRUD operations
"""
from typing import Optional
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.compound import Compound
from app.schemas.compound import CompoundCreate, CompoundUpdate


class CRUDCompound(CRUDBase[Compound, CompoundCreate, CompoundUpdate]):
    """CRUD operations for Compound"""

    def get_by_smiles(self, db: Session, *, smiles: str) -> Optional[Compound]:
        """Get compound by SMILES"""
        return db.query(Compound).filter(Compound.smiles == smiles).first()

    def get_by_inchikey(self, db: Session, *, inchikey: str) -> Optional[Compound]:
        """Get compound by InChiKey"""
        return db.query(Compound).filter(Compound.inchikey == inchikey).first()

    def get_by_carbon_number(self, db: Session, *, carbon_number: int, skip: int = 0, limit: int = 100):
        """Get compounds by carbon number"""
        return (
            db.query(Compound)
            .filter(Compound.carbon_number == carbon_number)
            .offset(skip)
            .limit(limit)
            .all()
        )


# Create instance
compound = CRUDCompound(Compound)
