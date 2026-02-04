from typing import Optional
from pydantic import BaseModel, Field


# User Input Models
class CompanyInput(BaseModel):
    description: Optional[str] = None
    vision: Optional[str] = None
    target_markets: Optional[list[str]] = None
    tech_stack: Optional[list[str]] = None
    themes: Optional[list[str]] = None
    associated_words: list[str] = Field(..., min_length=1)
    favorite_media: Optional[list[str]] = None
    desired_perception: Optional[str] = None


# Word Root Models
class WordRoot(BaseModel):
    word: str
    meaning: str
    origin: Optional[str] = None


class RootsResponse(BaseModel):
    roots: list[WordRoot]


# Name Generation Models
class NameGenerationConfig(BaseModel):
    min_syllables: int = Field(default=2, ge=1, le=6)
    max_syllables: int = Field(default=4, ge=1, le=6)
    min_length: int = Field(default=4, ge=3, le=20)
    max_length: int = Field(default=12, ge=3, le=20)
    include_gibberish: bool = False
    gibberish_style: Optional[str] = Field(default="professional", pattern="^(playful|professional|tech-y)$")


class NameGenerationRequest(BaseModel):
    roots: list[WordRoot]
    config: NameGenerationConfig


class NamesResponse(BaseModel):
    names: list[str]


# Domain Models
class DomainCheckRequest(BaseModel):
    names: list[str]
    extensions: list[str] = Field(default=[".com", ".io"])


class DomainResult(BaseModel):
    extension: str
    available: bool
    price: Optional[float] = None


class NameDomainResult(BaseModel):
    name: str
    domains: list[DomainResult]


class DomainCheckResponse(BaseModel):
    results: list[NameDomainResult]


# Company Search Models
class CompanySearchRequest(BaseModel):
    names: list[str]
    user_company: CompanyInput
    limit: int = Field(default=10, ge=1, le=50)


class ExistingCompany(BaseModel):
    name: str
    description: Optional[str] = None
    url: Optional[str] = None
    industry: Optional[str] = None


class NameSearchResult(BaseModel):
    name: str
    existing_companies: list[ExistingCompany]
    similarity_score: float = Field(ge=0, le=1)


class CompanySearchResponse(BaseModel):
    results: list[NameSearchResult]


# Combined Result Model for Frontend
class CandidateName(BaseModel):
    name: str
    domains: list[DomainResult] = []
    similarity_score: Optional[float] = None
    existing_companies: list[ExistingCompany] = []
    appropriateness_score: Optional[float] = None
