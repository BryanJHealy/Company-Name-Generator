from .generate import router as generate_router
from .domains import router as domains_router
from .search import router as search_router

__all__ = ["generate_router", "domains_router", "search_router"]
