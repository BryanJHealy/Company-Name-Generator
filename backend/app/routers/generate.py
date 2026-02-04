from fastapi import APIRouter, HTTPException

from ..models.schemas import (
    CompanyInput,
    RootsResponse,
    NameGenerationRequest,
    NamesResponse,
)
from ..services.openai_service import OpenAIService

router = APIRouter()


@router.post("/roots", response_model=RootsResponse)
async def generate_roots(company_input: CompanyInput):
    """Generate word roots from company input."""
    try:
        service = OpenAIService()
        roots = await service.generate_roots(company_input)
        return RootsResponse(roots=roots)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/names", response_model=NamesResponse)
async def generate_names(request: NameGenerationRequest):
    """Generate company names from word roots."""
    try:
        service = OpenAIService()
        names = await service.generate_names(request.roots, request.config)
        return NamesResponse(names=names)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
