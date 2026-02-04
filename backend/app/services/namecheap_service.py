import xml.etree.ElementTree as ET
import httpx

from ..config import get_settings
from ..models.schemas import DomainResult, NameDomainResult


class NamecheapService:
    BASE_URL = "https://api.namecheap.com/xml.response"

    def __init__(self):
        settings = get_settings()
        self.api_user = settings.namecheap_api_user
        self.api_key = settings.namecheap_api_key
        self.username = settings.namecheap_username
        self.client_ip = settings.namecheap_client_ip

    async def check_domains(
        self,
        names: list[str],
        extensions: list[str]
    ) -> list[NameDomainResult]:
        results = []

        for name in names:
            domain_results = await self._check_name_domains(name, extensions)
            results.append(NameDomainResult(name=name, domains=domain_results))

        return results

    async def _check_name_domains(
        self,
        name: str,
        extensions: list[str]
    ) -> list[DomainResult]:
        domains_to_check = [
            f"{name.lower()}{ext.lstrip('.')}" if not ext.startswith('.') else f"{name.lower()}{ext}"
            for ext in extensions
        ]
        domains_to_check = [d.replace('.', '') + '.' + ext.lstrip('.') for d, ext in zip([name.lower()] * len(extensions), extensions)]

        # Build domain list for API
        domain_list = ",".join([f"{name.lower()}{ext}" for ext in extensions])

        params = {
            "ApiUser": self.api_user,
            "ApiKey": self.api_key,
            "UserName": self.username,
            "ClientIp": self.client_ip,
            "Command": "namecheap.domains.check",
            "DomainList": domain_list,
        }

        results = []

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(self.BASE_URL, params=params, timeout=30.0)
                response.raise_for_status()

                root = ET.fromstring(response.text)
                ns = {"nc": "http://api.namecheap.com/xml.response"}

                # Parse domain check results
                domain_results = root.findall(".//nc:DomainCheckResult", ns)
                if not domain_results:
                    # Try without namespace
                    domain_results = root.findall(".//DomainCheckResult")

                for domain_elem in domain_results:
                    domain = domain_elem.get("Domain", "")
                    available = domain_elem.get("Available", "false").lower() == "true"

                    # Extract extension from domain
                    for ext in extensions:
                        clean_ext = ext if ext.startswith('.') else f".{ext}"
                        if domain.endswith(clean_ext.lstrip('.')):
                            price = await self._get_domain_price(domain) if available else None
                            results.append(DomainResult(
                                extension=clean_ext,
                                available=available,
                                price=price
                            ))
                            break

        except Exception as e:
            # Return unavailable for all extensions on error
            for ext in extensions:
                clean_ext = ext if ext.startswith('.') else f".{ext}"
                results.append(DomainResult(
                    extension=clean_ext,
                    available=False,
                    price=None
                ))

        # Ensure we have a result for each extension
        found_extensions = {r.extension for r in results}
        for ext in extensions:
            clean_ext = ext if ext.startswith('.') else f".{ext}"
            if clean_ext not in found_extensions:
                results.append(DomainResult(
                    extension=clean_ext,
                    available=False,
                    price=None
                ))

        return results

    async def _get_domain_price(self, domain: str) -> float | None:
        # Get pricing using the domains.getPricing API
        # For simplicity, we'll use estimated prices based on extension
        extension = "." + domain.split(".")[-1]

        # Default prices by extension (approximate retail prices)
        default_prices = {
            ".com": 12.99,
            ".io": 39.99,
            ".co": 29.99,
            ".ai": 79.99,
            ".app": 14.99,
            ".dev": 12.99,
            ".tech": 9.99,
            ".xyz": 9.99,
        }

        return default_prices.get(extension, 14.99)
