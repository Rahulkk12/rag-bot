"""routes/rag.py — PDF upload & query endpoints"""

from typing import List

from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.models import (
    PDFUploadResponse,
    MultiPDFUploadResponse,
    PDFQueryRequest,
    PDFQueryResponse,
)
from backend.services import rag as rag_service
from backend.services import llm as llm_service

router = APIRouter()


@router.post("/upload-pdf", response_model=MultiPDFUploadResponse)
async def upload_pdf(files: List[UploadFile] = File(...)):
    """
    Accept one or more PDF files, extract text, embed chunks, and append
    each to the shared FAISS index.  Previously indexed PDFs are NOT replaced —
    all uploads accumulate in the same index until /pdf-reset is called.
    """
    if not files:
        raise HTTPException(status_code=400, detail="No files provided.")

    results: List[PDFUploadResponse] = []
    errors: List[str] = []

    for file in files:
        if not file.filename.lower().endswith(".pdf"):
            errors.append(f"'{file.filename}' is not a PDF — skipped.")
            continue

        pdf_bytes = await file.read()
        if len(pdf_bytes) == 0:
            errors.append(f"'{file.filename}' is empty — skipped.")
            continue

        try:
            n_chunks = rag_service.ingest_pdf(pdf_bytes, file.filename)
            results.append(
                PDFUploadResponse(
                    filename=file.filename,
                    chunks_indexed=n_chunks,
                    message=f"✅ Indexed {n_chunks} chunks from '{file.filename}'.",
                )
            )
        except ValueError as e:
            errors.append(f"'{file.filename}': {e}")

    if not results and errors:
        raise HTTPException(status_code=422, detail="; ".join(errors))

    total_chunks = sum(r.chunks_indexed for r in results)
    status = rag_service.get_status()

    return MultiPDFUploadResponse(
        files=results,
        total_files=len(results),
        total_chunks_indexed=total_chunks,
        all_filenames=status["filenames"],
        errors=errors,
        message=(
            f"✅ Indexed {len(results)} file(s) · {total_chunks} new chunks · "
            f"{status['chunks']} total chunks in index."
            + (f" ⚠ {len(errors)} skipped." if errors else "")
        ),
    )


@router.post("/pdf-reset")
async def pdf_reset():
    """Clear the FAISS index and remove all loaded PDFs."""
    rag_service.reset()
    return {"message": "🗑 PDF index cleared. You can upload new files."}


@router.post("/query-pdf", response_model=PDFQueryResponse)
async def query_pdf(req: PDFQueryRequest):
    """
    Retrieve relevant chunks from all loaded PDFs and answer with the LLM.
    """
    status = rag_service.get_status()
    if not status["loaded"]:
        raise HTTPException(
            status_code=404,
            detail="No PDFs are currently loaded. Please upload one first.",
        )

    chunks, _ = rag_service.query(req.question, top_k=req.top_k)
    if not chunks:
        raise HTTPException(
            status_code=404, detail="No relevant content found in the documents."
        )

    rag_context = "\n\n---\n\n".join(chunks)
    answer = llm_service.chat(
        history=[],
        user_message=req.question,
        rag_context=rag_context,
    )

    return PDFQueryResponse(answer=answer, source_chunks=chunks)


@router.get("/pdf-status")
async def pdf_status():
    """Return whether PDFs are currently loaded and their metadata."""
    return rag_service.get_status()
