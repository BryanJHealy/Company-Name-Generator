from fastapi import APIRouter, HTTPException

from ..models.schemas import (
    CompanySearchRequest,
    CompanySearchResponse,
    NameSearchResult,
)
from ..services.brave_service import BraveService
from ..services.similarity_service import SimilarityService

router = APIRouter()


@router.post("/companies", response_model=CompanySearchResponse)
async def search_companies(request: CompanySearchRequest):
    """Search for existing companies with similar names."""
    try:
        brave_service = BraveService()
        similarity_service = SimilarityService()

        results = []
        names_to_search = request.names[:request.limit]

        for name in names_to_search:
            existing_companies = await brave_service.search_company(name)
            similarity_score = await similarity_service.calculate_similarity(
                request.user_company,
                existing_companies
            )

            results.append(NameSearchResult(
                name=name,
                existing_companies=existing_companies,
                similarity_score=similarity_score
            ))

        return CompanySearchResponse(results=results)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
