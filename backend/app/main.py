import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.chat import router as chat_router
from app.services.vector_store import get_collection
from app.services.document_loader import DATA_DIR, CATEGORIES


app = FastAPI(
    title="FinBase Customer Support Assistant",
    description="AI-powered FinTech Customer Support Assistant using RAG",
    version="1.0.0"
)


allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


app.include_router(chat_router)


@app.get("/")
def home():

    return {
        "message": "FinBase Customer Support Assistant is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():

    try:

        collection = get_collection()
        indexed_chunks = collection.count()

        missing_documents = [
            filename
            for filename in CATEGORIES
            if not (DATA_DIR / filename).is_file()
        ]

        status = (
            "healthy"
            if indexed_chunks > 0 and not missing_documents
            else "degraded"
        )

        return {
            "status": status,
            "indexed_chunks": indexed_chunks,
            "missing_documents": missing_documents
        }

    except Exception:

        return {
            "status": "unhealthy",
            "message": "Knowledge base is unavailable"
        }