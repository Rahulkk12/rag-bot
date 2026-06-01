"""
main.py — NeuraChat FastAPI application entrypoint.

Run with:
    uvicorn backend.main:app --reload --port 8000
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes import chat, sentiment, rag

# ── App ────────────────────────────────────────────────────────────────────────
app = FastAPI(
    title="NeuraChat API",
    description="AI Chat backend: Claude LLM + DistilBERT Sentiment + FAISS RAG",
    version="1.0.0",
)

# ── CORS — allow React dev server ──────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ────────────────────────────────────────────────────────────────────
app.include_router(chat.router, prefix="/api")
app.include_router(sentiment.router, prefix="/api")
app.include_router(rag.router, prefix="/api")


# ── Health check ───────────────────────────────────────────────────────────────
@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "NeuraChat API v1.0.0"}
