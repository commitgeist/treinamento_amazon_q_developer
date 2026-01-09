from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import settings
from .api.routes import router as api_router


def get_application() -> FastAPI:
    app = FastAPI(
        title="CRUD V1 API",
        version="1.0.0",
        description="API CRUD de exemplo usando FastAPI e MongoDB.",
        contact={"name": "Dev Team"},
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health", tags=["health"])  # simple probe for Docker/CI
    async def health():
        return {"status": "ok"}

    app.include_router(api_router, prefix="/api")

    return app


app = get_application()
