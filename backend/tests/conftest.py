import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.models.schemas import CompanyInput, WordRoot, NameGenerationConfig


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def sample_company_input():
    return CompanyInput(
        description="A tech startup focused on AI-powered productivity tools",
        vision="To make work effortless through intelligent automation",
        target_markets=["enterprise", "startups"],
        tech_stack=["Python", "React", "OpenAI"],
        themes=["innovation", "efficiency", "intelligence"],
        associated_words=["smart", "flow", "boost", "think"],
        favorite_media=["Iron Man", "Ex Machina"],
        desired_perception="cutting-edge, reliable, innovative"
    )


@pytest.fixture
def sample_roots():
    return [
        WordRoot(word="flux", meaning="flow, change", origin="Latin"),
        WordRoot(word="nova", meaning="new, bright star", origin="Latin"),
        WordRoot(word="cog", meaning="thinking, awareness", origin="Latin"),
        WordRoot(word="zen", meaning="meditation, calm", origin="Japanese"),
    ]


@pytest.fixture
def sample_name_config():
    return NameGenerationConfig(
        min_syllables=2,
        max_syllables=4,
        min_length=4,
        max_length=12,
        include_gibberish=False
    )


@pytest.fixture
def mock_openai_roots_response():
    return {
        "roots": [
            {"word": "flux", "meaning": "flow, change", "origin": "Latin"},
            {"word": "nova", "meaning": "new, bright star", "origin": "Latin"},
            {"word": "cog", "meaning": "thinking, awareness", "origin": "Latin"},
        ]
    }


@pytest.fixture
def mock_openai_names_response():
    return {
        "names": ["Fluxify", "NovaFlow", "CogWave", "ZenFlux", "ThinkNova"]
    }


@pytest.fixture
def mock_brave_search_response():
    return {
        "web": {
            "results": [
                {
                    "title": "TechFlow Inc - Software Solutions",
                    "description": "TechFlow provides enterprise software solutions for businesses.",
                    "url": "https://techflow.example.com"
                },
                {
                    "title": "FlowTech Industries",
                    "description": "Manufacturing and industrial automation company.",
                    "url": "https://flowtech.example.com"
                }
            ]
        }
    }


@pytest.fixture
def mock_namecheap_response():
    return """<?xml version="1.0" encoding="utf-8"?>
    <ApiResponse Status="OK" xmlns="http://api.namecheap.com/xml.response">
        <CommandResponse Type="namecheap.domains.check">
            <DomainCheckResult Domain="fluxify.com" Available="true"/>
            <DomainCheckResult Domain="fluxify.io" Available="false"/>
        </CommandResponse>
    </ApiResponse>"""
