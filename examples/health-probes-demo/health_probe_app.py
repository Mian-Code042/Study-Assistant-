"""AI-assisted educational example: dependency-aware health endpoints."""
import os
from collections.abc import Callable

from fastapi import FastAPI
from fastapi.responses import JSONResponse


def simulated_index_ready() -> bool:
    """Only simulates a vector index. Does not call an external service."""
    return os.getenv("DEMO_VECTOR_INDEX_READY", "true").lower() == "true"


def create_app(index_ready: Callable[[], bool] = simulated_index_ready) -> FastAPI:
    app = FastAPI(title="RAG Health Probes Demo")

    @app.get("/live")
    def live():
        return {"status": "alive"}

    @app.get("/ready")
    def ready():
        try:
            available = index_ready()
        except Exception:
            # A real service should log details internally without exposing them.
            available = False
        if not available:
            return JSONResponse(
                status_code=503, content={"status": "not_ready"}
            )
        return {"status": "ready"}

    return app


app = create_app()
