import pytest
from unittest.mock import AsyncMock, patch, MagicMock
import httpx

from app.services.brave_service import BraveService
from app.services.similarity_service import SimilarityService
from app.models.schemas import ExistingCompany


class TestBraveService:
    @pytest.fixture
    def brave_service(self):
        return BraveService()

    @pytest.mark.asyncio
    async def test_search_company_success(self, brave_service, mock_brave_search_response):
        mock_response = MagicMock()
        mock_response.json.return_value = mock_brave_search_response
        mock_response.raise_for_status = MagicMock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_instance = AsyncMock()
            mock_client.return_value.__aenter__.return_value = mock_instance
            mock_instance.get.return_value = mock_response

            companies = await brave_service.search_company("TechFlow")

            assert len(companies) == 2
            assert companies[0].name == "TechFlow Inc - Software Solutions"
            assert "enterprise" in companies[0].description

    @pytest.mark.asyncio
    async def test_search_company_handles_error(self, brave_service):
        with patch('httpx.AsyncClient') as mock_client:
            mock_instance = AsyncMock()
            mock_client.return_value.__aenter__.return_value = mock_instance
            mock_instance.get.side_effect = httpx.RequestError("API Error")

            companies = await brave_service.search_company("TestCo")

            assert companies == []

    def test_extract_industry(self, brave_service):
        assert brave_service._extract_industry("software development platform") == "technology"
        assert brave_service._extract_industry("financial services and banking") == "finance"
        assert brave_service._extract_industry("healthcare solutions") == "healthcare"
        assert brave_service._extract_industry("random text") is None

    def test_parse_results(self, brave_service, mock_brave_search_response):
        companies = brave_service._parse_results(mock_brave_search_response)

        assert len(companies) == 2
        assert companies[0].url == "https://techflow.example.com"


class TestSimilarityService:
    @pytest.fixture
    def similarity_service(self):
        return SimilarityService()

    @pytest.mark.asyncio
    async def test_calculate_similarity(self, similarity_service, sample_company_input):
        existing_companies = [
            ExistingCompany(
                name="Test Company",
                description="AI-powered productivity tools for enterprises",
                url="https://test.com"
            )
        ]

        mock_embedding = [0.1] * 1536

        with patch.object(
            similarity_service.openai_service,
            'get_embedding',
            new_callable=AsyncMock
        ) as mock_get_embedding:
            mock_get_embedding.return_value = mock_embedding

            score = await similarity_service.calculate_similarity(
                sample_company_input,
                existing_companies
            )

            assert 0 <= score <= 1
            assert mock_get_embedding.call_count == 2

    @pytest.mark.asyncio
    async def test_calculate_similarity_empty_companies(self, similarity_service, sample_company_input):
        score = await similarity_service.calculate_similarity(
            sample_company_input,
            []
        )

        assert score == 0.0

    def test_cosine_similarity(self, similarity_service):
        vec1 = [1.0, 0.0, 0.0]
        vec2 = [1.0, 0.0, 0.0]
        similarity = similarity_service._cosine_similarity(vec1, vec2)
        assert similarity == 1.0  # Identical vectors

        vec3 = [-1.0, 0.0, 0.0]
        similarity = similarity_service._cosine_similarity(vec1, vec3)
        assert similarity == 0.0  # Opposite vectors

    def test_build_company_description(self, similarity_service, sample_company_input):
        description = similarity_service._build_company_description(sample_company_input)

        assert "tech startup" in description
        assert "enterprise" in description


class TestSearchEndpoint:
    def test_search_companies_endpoint(self, client, sample_company_input, mock_brave_search_response):
        mock_brave_response = MagicMock()
        mock_brave_response.json.return_value = mock_brave_search_response
        mock_brave_response.raise_for_status = MagicMock()

        mock_embedding = [0.1] * 1536

        with patch('httpx.AsyncClient') as mock_http_client, \
             patch('app.services.openai_service.AsyncOpenAI') as mock_openai:

            # Mock HTTP client for Brave
            mock_http_instance = AsyncMock()
            mock_http_client.return_value.__aenter__.return_value = mock_http_instance
            mock_http_instance.get.return_value = mock_brave_response

            # Mock OpenAI client for embeddings
            mock_openai_instance = MagicMock()
            mock_openai.return_value = mock_openai_instance
            mock_embedding_response = MagicMock()
            mock_embedding_response.data = [MagicMock()]
            mock_embedding_response.data[0].embedding = mock_embedding
            mock_openai_instance.embeddings.create = AsyncMock(return_value=mock_embedding_response)

            response = client.post(
                "/api/search/companies",
                json={
                    "names": ["TechFlow", "NovaAI"],
                    "user_company": sample_company_input.model_dump(),
                    "limit": 10
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert "results" in data
