from fastapi import APIRouter, HTTPException

from ..models.schemas import DomainCheckRequest, DomainCheckResponse
from ..services.namecheap_service import NamecheapService

router = APIRouter()


@router.post("/check", response_model=DomainCheckResponse)
async def check_domains(request: DomainCheckRequest):
    """Check domain availability and pricing for given names."""
    try:
        service = NamecheapService()
        results = await service.check_domains(request.names, request.extensions)
        return DomainCheckResponse(results=results)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
