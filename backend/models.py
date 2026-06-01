from pydantic import BaseModel
from typing import Optional, List


# ── Chat ──────────────────────────────────────────────────────────────────────

class Message(BaseModel):
    role: str          # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    history: List[Message] = []
    use_pdf: bool = False   # Whether to inject RAG context from uploaded PDF


class ChatResponse(BaseModel):
    reply: str
    used_rag: bool = False
    rag_source_chunks: List[str] = []


# ── Sentiment ─────────────────────────────────────────────────────────────────

class SentimentRequest(BaseModel):
    text: str


class SentimentResponse(BaseModel):
    label: str          # "POSITIVE" | "NEGATIVE"
    score: float        # 0.0 – 1.0 confidence
    emoji: str
    color: str          # CSS hex for frontend badge


# ── RAG / PDF ─────────────────────────────────────────────────────────────────

class PDFUploadResponse(BaseModel):
    filename: str
    chunks_indexed: int
    message: str


class MultiPDFUploadResponse(BaseModel):
    files: List["PDFUploadResponse"]   # per-file results
    total_files: int
    total_chunks_indexed: int
    all_filenames: List[str]            # every file currently in the index
    errors: List[str] = []             # skipped files with reasons
    message: str


class PDFQueryRequest(BaseModel):
    question: str
    top_k: int = 3


class PDFQueryResponse(BaseModel):
    answer: str
    source_chunks: List[str]
