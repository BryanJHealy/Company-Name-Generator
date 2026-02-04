import pytest
from unittest.mock import AsyncMock, patch, MagicMock
import httpx

from app.services.namecheap_service import NamecheapService


class TestNamecheapService:
    @pytest.fixture
    def namecheap_service(self):
        return NamecheapService()

    @pytest.mark.asyncio
    async def test_check_domains_success(self, namecheap_service, mock_namecheap_response):
        mock_response = MagicMock()
        mock_response.text = mock_namecheap_response
        mock_response.raise_for_status = MagicMock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_instance = AsyncMock()
            mock_client.return_value.__aenter__.return_value = mock_instance
            mock_instance.get.return_value = mock_response

            results = await namecheap_service.check_domains(
                ["fluxify"],
                [".com", ".io"]
            )

            assert len(results) == 1
            assert results[0].name == "fluxify"
            assert len(results[0].domains) == 2

    @pytest.mark.asyncio
    async def test_check_domains_handles_error(self, namecheap_service):
        with patch('httpx.AsyncClient') as mock_client:
            mock_instance = AsyncMock()
            mock_client.return_value.__aenter__.return_value = mock_instance
            mock_instance.get.side_effect = httpx.RequestError("Connection failed")

            results = await namecheap_service.check_domains(
                ["testname"],
                [".com"]
            )

            assert len(results) == 1
            assert results[0].name == "testname"
            # Should have fallback results
            assert len(results[0].domains) >= 1

    @pytest.mark.asyncio
    async def test_get_domain_price(self, namecheap_service):
        price = await namecheap_service._get_domain_price("test.com")
        assert price == 12.99

        price = await namecheap_service._get_domain_price("test.io")
        assert price == 39.99

        price = await namecheap_service._get_domain_price("test.ai")
        assert price == 79.99


class TestDomainsEndpoint:
    def test_check_domains_endpoint(self, client, mock_namecheap_response):
        mock_response = MagicMock()
        mock_response.text = mock_namecheap_response
        mock_response.raise_for_status = MagicMock()

        with patch('httpx.AsyncClient') as mock_client:
            mock_instance = AsyncMock()
            mock_client.return_value.__aenter__.return_value = mock_instance
            mock_instance.get.return_value = mock_response

            response = client.post(
                "/api/domains/check",
                json={
                    "names": ["fluxify", "novaflow"],
                    "extensions": [".com", ".io"]
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert "results" in data
            assert len(data["results"]) == 2
