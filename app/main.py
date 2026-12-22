from fastapi import FastAPI

app = FastAPI(
    title="DevOps FastAPI Service",
    description="Учебный сервис для практики FastAPI, Docker и GitHub Actions.",
    version="1.0.0",
)


@app.get("/", tags=["service"])
async def root() -> dict[str, str]:
    """Return basic information about the service."""
    return {
        "service": "devops-fastapi",
        "message": "FastAPI service is running",
        "health": "/health",
        "docs": "/docs",
    }


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    """Return the health status used by Docker and CI."""
    return {"status": "ok"}
