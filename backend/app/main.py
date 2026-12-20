
"""SafeClick FastAPI application and static frontend."""

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.app.routes.analyze import router
from backend.app.utils.errors import (
    enforce_content_type,
    register_error_handlers,
)

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend"

DEFAULT_ALLOWED_ORIGINS = (
    "https://safeclick-frontend.vercel.app,"
    "http://localhost:5500,"
    "http://127.0.0.1:5500"
)


def allowed_origins():
    raw = os.environ.get(
        "ALLOWED_ORIGINS",
        DEFAULT_ALLOWED_ORIGINS
    )

    return [
        origin.strip().rstrip("/")
        for origin in raw.split(",")
        if origin.strip()
    ]


app = FastAPI(
    title="SafeClick API",
    version="1.0.0"
)

# Middleware
app.middleware("http")(enforce_content_type)


@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Cache-Control"] = "no-store"

    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins(),
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)

register_error_handlers(app)

# API routes
app.include_router(router)


@app.get("/api/health")
async def health():
    from backend.app.services.llm_client import available

    return {
        "status": "ok",
        "ai_configured": available()
    }


# Serve frontend files.
# Keep this mount LAST so it does not intercept API routes.
if FRONTEND_DIR.exists():
    app.mount(
        "/",
        StaticFiles(
            directory=str(FRONTEND_DIR),
            html=True
        ),
        name="frontend"
    )
