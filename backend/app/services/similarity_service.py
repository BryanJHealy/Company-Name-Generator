import numpy as np

from ..models.schemas import CompanyInput, ExistingCompany
from .openai_service import OpenAIService


class SimilarityService:
    def __init__(self, openai_service: OpenAIService | None = None):
        self.openai_service = openai_service or OpenAIService()

    async def calculate_similarity(
        self,
        user_company: CompanyInput,
        existing_companies: list[ExistingCompany]
    ) -> float:
        if not existing_companies:
            return 0.0

        # Build user company description for embedding
        user_description = self._build_company_description(user_company)
        user_embedding = await self.openai_service.get_embedding(user_description)

        max_similarity = 0.0

        for company in existing_companies:
            if not company.description:
                continue

            company_embedding = await self.openai_service.get_embedding(company.description)
            similarity = self._cosine_similarity(user_embedding, company_embedding)
            max_similarity = max(max_similarity, similarity)

        return max_similarity

    def _build_company_description(self, company: CompanyInput) -> str:
        parts = []

        if company.description:
            parts.append(company.description)
        if company.vision:
            parts.append(f"Vision: {company.vision}")
        if company.target_markets:
            parts.append(f"Markets: {', '.join(company.target_markets)}")
        if company.tech_stack:
            parts.append(f"Technology: {', '.join(company.tech_stack)}")
        if company.themes:
            parts.append(f"Themes: {', '.join(company.themes)}")
        if company.desired_perception:
            parts.append(f"Perception: {company.desired_perception}")

        return " ".join(parts) if parts else " ".join(company.associated_words)

    def _cosine_similarity(self, vec1: list[float], vec2: list[float]) -> float:
        a = np.array(vec1)
        b = np.array(vec2)

        dot_product = np.dot(a, b)
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)

        if norm_a == 0 or norm_b == 0:
            return 0.0

        similarity = dot_product / (norm_a * norm_b)
        # Normalize to 0-1 range (cosine similarity is -1 to 1)
        return float((similarity + 1) / 2)
