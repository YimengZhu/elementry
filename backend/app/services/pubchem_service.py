"""
PubChem Service

Handles PubChem API integration
"""
from typing import Optional, Dict, Any
import requests
from sqlalchemy.orm import Session

from app.core.config import settings


class PubChemService:
    """Service for PubChem API operations"""

    def __init__(self):
        self.base_url = settings.PUBCHEM_API_BASE

    def inchikey_to_smiles(self, inchikey: str, db: Session) -> Optional[str]:
        """
        Convert InChiKey to SMILES using PubChem API

        TODO: Implement InChiKey to SMILES conversion
        - Check cache first
        - Call PubChem API
        - Parse response
        - Cache result
        - Return SMILES
        """
        raise NotImplementedError("InChiKey to SMILES conversion not implemented yet")

    def get_boiling_point(self, smiles: str, db: Session) -> Optional[float]:
        """
        Get boiling point from PubChem

        TODO: Implement boiling point retrieval
        - Search by SMILES
        - Get compound properties
        - Extract boiling point
        - Return value
        """
        raise NotImplementedError("Boiling point retrieval not implemented yet")

    def get_compound_properties(self, cid: int) -> Dict[str, Any]:
        """
        Get compound properties from PubChem by CID

        TODO: Implement property retrieval
        - Call PubChem API
        - Parse response
        - Return properties dictionary
        """
        raise NotImplementedError("Compound properties not implemented yet")


# Create service instance
pubchem_service = PubChemService()
