import pytest
from unittest.mock import AsyncMock, patch, MagicMock
import json

from app.services.openai_service import OpenAIService
from app.models.schemas import CompanyInput, WordRoot, NameGenerationConfig


@pytest.fixture
def openai_service():
    return OpenAIService()


class TestOpenAIService:
    @pytest.mark.asyncio
    async def test_generate_roots(self, sample_company_input, mock_openai_roots_response):
        service = OpenAIService()

        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = json.dumps(mock_openai_roots_response)

        with patch.object(service.client.chat.completions, 'create', new_callable=AsyncMock) as mock_create:
            mock_create.return_value = mock_response

            roots = await service.generate_roots(sample_company_input)

            assert len(roots) == 3
            assert roots[0].word == "flux"
            assert roots[0].meaning == "flow, change"
            mock_create.assert_called_once()

    @pytest.mark.asyncio
    async def test_generate_names(self, sample_roots, sample_name_config, mock_openai_names_response):
        service = OpenAIService()

        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = json.dumps(mock_openai_names_response)

        with patch.object(service.client.chat.completions, 'create', new_callable=AsyncMock) as mock_create:
            mock_create.return_value = mock_response

            names = await service.generate_names(sample_roots, sample_name_config)

            assert len(names) == 5
            assert "Fluxify" in names
            assert "NovaFlow" in names
            mock_create.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_embedding(self):
        service = OpenAIService()

        mock_response = MagicMock()
        mock_response.data = [MagicMock()]
        mock_response.data[0].embedding = [0.1, 0.2, 0.3] * 512

        with patch.object(service.client.embeddings, 'create', new_callable=AsyncMock) as mock_create:
            mock_create.return_value = mock_response

            embedding = await service.get_embedding("test text")

            assert len(embedding) == 1536
            mock_create.assert_called_once()

    def test_build_roots_prompt(self, sample_company_input):
        service = OpenAIService()
        prompt = service._build_roots_prompt(sample_company_input)

        assert "A tech startup" in prompt
        assert "smart" in prompt
        assert "innovation" in prompt

    def test_build_names_prompt(self, sample_roots, sample_name_config):
        service = OpenAIService()
        prompt = service._build_names_prompt(sample_roots, sample_name_config)

        assert "flux" in prompt
        assert "2 to 4" in prompt  # syllables
        assert "4 to 12" in prompt  # length


class TestGenerateEndpoints:
    def test_generate_roots_endpoint(self, client, sample_company_input, mock_openai_roots_response):
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = json.dumps(mock_openai_roots_response)

        with patch('app.services.openai_service.AsyncOpenAI') as mock_client:
            mock_instance = MagicMock()
            mock_client.return_value = mock_instance
            mock_instance.chat.completions.create = AsyncMock(return_value=mock_response)

            response = client.post(
                "/api/generate/roots",
                json=sample_company_input.model_dump()
            )

            assert response.status_code == 200
            data = response.json()
            assert "roots" in data

    def test_generate_names_endpoint(self, client, sample_roots, sample_name_config, mock_openai_names_response):
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = json.dumps(mock_openai_names_response)

        with patch('app.services.openai_service.AsyncOpenAI') as mock_client:
            mock_instance = MagicMock()
            mock_client.return_value = mock_instance
            mock_instance.chat.completions.create = AsyncMock(return_value=mock_response)

            response = client.post(
                "/api/generate/names",
                json={
                    "roots": [r.model_dump() for r in sample_roots],
                    "config": sample_name_config.model_dump()
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert "names" in data
