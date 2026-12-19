
"""Run SafeClick frontend and backend together."""

import os
import multiprocessing
from pathlib import Path

import uvicorn
from dotenv import load_dotenv


def main():
    project_dir = Path(__file__).resolve().parent

    load_dotenv(project_dir / ".env")

    uvicorn.run(
        "backend.app.main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8000")),
        reload=os.getenv("RELOAD", "false").lower()
        in {"1", "true", "yes", "on"},
    )


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
