from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .routers import generate_router, domains_router, search_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Generate company names, check domain availability, and search for existing companies",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate_router, prefix="/api/generate", tags=["generate"])
app.include_router(domains_router, prefix="/api/domains", tags=["domains"])
app.include_router(search_router, prefix="/api/search", tags=["search"])


@app.get("/")
async def root():
    return {"message": "Company Name Generator API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
