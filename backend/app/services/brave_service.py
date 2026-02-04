import httpx

from ..config import get_settings
from ..models.schemas import ExistingCompany


class BraveService:
    BASE_URL = "https://api.search.brave.com/res/v1/web/search"

    def __init__(self):
        settings = get_settings()
        self.api_key = settings.brave_api_key

    async def search_company(self, name: str) -> list[ExistingCompany]:
        query = f"{name} company"

        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": self.api_key,
        }

        params = {
            "q": query,
            "count": 10,  # Get up to 10 results
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self.BASE_URL,
                    headers=headers,
                    params=params,
                    timeout=30.0
                )
                response.raise_for_status()

                data = response.json()
                return self._parse_results(data)

        except Exception:
            return []

    def _parse_results(self, data: dict) -> list[ExistingCompany]:
        companies = []
        web_results = data.get("web", {}).get("results", [])

        for result in web_results:
            title = result.get("title", "")
            description = result.get("description", "")
            url = result.get("url", "")

            # Try to extract company info from the result
            industry = self._extract_industry(description)

            companies.append(ExistingCompany(
                name=title,
                description=description,
                url=url,
                industry=industry
            ))

        return companies

    def _extract_industry(self, description: str) -> str | None:
        # Simple keyword-based industry detection
        industry_keywords = {
            "technology": ["software", "tech", "app", "platform", "digital", "cloud", "AI", "data"],
            "finance": ["bank", "financial", "invest", "payment", "fintech", "insurance"],
            "healthcare": ["health", "medical", "pharma", "biotech", "wellness"],
            "retail": ["shop", "store", "retail", "ecommerce", "marketplace"],
            "media": ["media", "entertainment", "content", "streaming", "news"],
            "education": ["education", "learning", "school", "university", "training"],
            "consulting": ["consulting", "advisory", "services", "solutions"],
        }

        description_lower = description.lower()

        for industry, keywords in industry_keywords.items():
            if any(keyword in description_lower for keyword in keywords):
                return industry

        return None
