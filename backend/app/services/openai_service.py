import json
from openai import AsyncOpenAI

from ..config import get_settings
from ..models.schemas import CompanyInput, WordRoot, NameGenerationConfig


class OpenAIService:
    def __init__(self):
        settings = get_settings()
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def generate_roots(self, company_input: CompanyInput) -> list[WordRoot]:
        prompt = self._build_roots_prompt(company_input)

        response = await self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert linguist and branding specialist.
                    Generate word roots that could be used to create company names.
                    Return a JSON array of objects with 'word', 'meaning', and 'origin' fields.
                    Focus on roots that are memorable, pronounceable, and evocative."""
                },
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.8,
        )

        content = response.choices[0].message.content
        data = json.loads(content)
        roots = data.get("roots", [])

        return [WordRoot(**root) for root in roots]

    async def generate_names(
        self,
        roots: list[WordRoot],
        config: NameGenerationConfig
    ) -> list[str]:
        prompt = self._build_names_prompt(roots, config)

        response = await self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert at creating company names.
                    Generate unique, memorable company names based on the provided word roots.
                    Return a JSON object with a 'names' array containing the generated names.
                    Names should be easy to pronounce and remember."""
                },
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.9,
        )

        content = response.choices[0].message.content
        data = json.loads(content)

        return data.get("names", [])

    async def get_embedding(self, text: str) -> list[float]:
        response = await self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text,
        )
        return response.data[0].embedding

    def _build_roots_prompt(self, company_input: CompanyInput) -> str:
        parts = ["Generate word roots for a company with the following characteristics:"]

        if company_input.description:
            parts.append(f"Description: {company_input.description}")
        if company_input.vision:
            parts.append(f"Vision: {company_input.vision}")
        if company_input.target_markets:
            parts.append(f"Target Markets: {', '.join(company_input.target_markets)}")
        if company_input.tech_stack:
            parts.append(f"Tech Stack: {', '.join(company_input.tech_stack)}")
        if company_input.themes:
            parts.append(f"Themes: {', '.join(company_input.themes)}")
        if company_input.associated_words:
            parts.append(f"Associated Words: {', '.join(company_input.associated_words)}")
        if company_input.favorite_media:
            parts.append(f"Favorite Media: {', '.join(company_input.favorite_media)}")
        if company_input.desired_perception:
            parts.append(f"Desired Perception: {company_input.desired_perception}")

        parts.append("\nGenerate 10-15 word roots that could be combined to create company names.")
        parts.append("Return as JSON: {\"roots\": [{\"word\": \"...\", \"meaning\": \"...\", \"origin\": \"...\"}]}")

        return "\n".join(parts)

    def _build_names_prompt(
        self,
        roots: list[WordRoot],
        config: NameGenerationConfig
    ) -> str:
        roots_text = "\n".join([
            f"- {root.word}: {root.meaning} (origin: {root.origin or 'unknown'})"
            for root in roots
        ])

        parts = [
            "Generate company names using these word roots:",
            roots_text,
            f"\nConstraints:",
            f"- Syllables: {config.min_syllables} to {config.max_syllables}",
            f"- Length: {config.min_length} to {config.max_length} characters",
        ]

        if config.include_gibberish:
            parts.append(f"- Include creative made-up words with a {config.gibberish_style} style")

        parts.append("\nGenerate 20-30 unique company names.")
        parts.append("You can combine roots, modify them, or create variations.")
        parts.append("Return as JSON: {\"names\": [\"Name1\", \"Name2\", ...]}")

        return "\n".join(parts)
