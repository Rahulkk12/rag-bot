"""routes/chat.py — POST /api/chat"""

from fastapi import APIRouter
from backend.models import ChatRequest, ChatResponse
from backend.services import llm as llm_service
from backend.services import rag as rag_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """
    Main chat endpoint. Accepts message + conversation history.
    If use_pdf=True and a PDF is loaded, RAG context is injected.
    """
    rag_context = ""
    source_chunks: list[str] = []
    used_rag = False

    if req.use_pdf:
        chunks, is_loaded = rag_service.query(req.message, top_k=3)
        if is_loaded and chunks:
            rag_context = "\n\n---\n\n".join(chunks)
            source_chunks = chunks
            used_rag = True

    reply = llm_service.chat(
        history=req.history,
        user_message=req.message,
        rag_context=rag_context,
    )

    return ChatResponse(
        reply=reply,
        used_rag=used_rag,
        rag_source_chunks=source_chunks,
    )
