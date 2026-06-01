"""
rag.py — FAISS + SentenceTransformers PDF Retrieval-Augmented Generation service.

Pipeline:
  PDF → PyMuPDF text extraction → sentence chunking
      → SentenceTransformer embeddings → FAISS index

Query:
  Question → embedding → FAISS search → top-k chunks → LLM context

Supports multiple PDFs: each ingestion APPENDS to the shared FAISS index.
"""

import re
from typing import List, Tuple

import fitz  # PyMuPDF
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# ── Model (loaded once) ───────────────────────────────────────────────────────
_embedder = SentenceTransformer("all-MiniLM-L6-v2")  # ~80MB, fast & accurate

# ── In-memory state ───────────────────────────────────────────────────────────
_index: faiss.IndexFlatL2 | None = None
_chunks: List[str] = []
_loaded_filenames: List[str] = []   # all uploaded file names


def _extract_text(pdf_bytes: bytes) -> str:
    """Extract all text from a PDF file using PyMuPDF."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    texts = []
    for page in doc:
        texts.append(page.get_text())
    doc.close()
    return "\n".join(texts)


def _chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> List[str]:
    """
    Split text into overlapping word-based chunks for better retrieval coverage.

    Args:
        text: Raw extracted text
        chunk_size: Number of words per chunk
        overlap: Number of words to overlap between consecutive chunks

    Returns:
        List of text chunk strings
    """
    # Normalise whitespace
    text = re.sub(r"\s+", " ", text).strip()
    words = text.split()

    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        if chunk.strip():
            chunks.append(chunk)
        start += chunk_size - overlap  # slide with overlap

    return chunks


def ingest_pdf(pdf_bytes: bytes, filename: str) -> int:
    """
    Parse a PDF, embed its chunks, and APPEND them to the shared FAISS index.
    Calling this multiple times accumulates all PDFs in one index.

    Args:
        pdf_bytes: Raw PDF file bytes
        filename: Original filename (for provenance)

    Returns:
        Number of new chunks indexed from this file.
    """
    global _index, _chunks, _loaded_filenames

    # Extract & chunk
    raw_text = _extract_text(pdf_bytes)
    new_chunks = _chunk_text(raw_text)
    if not new_chunks:
        raise ValueError("Could not extract any text from the PDF.")

    # Embed new chunks
    embeddings = np.array(
        _embedder.encode(new_chunks, show_progress_bar=False), dtype=np.float32
    )

    dim = embeddings.shape[1]

    if _index is None:
        # First upload — create fresh index
        _index = faiss.IndexFlatL2(dim)

    # Append embeddings to existing index
    _index.add(embeddings)
    _chunks.extend(new_chunks)

    # Track filename (avoid duplicates)
    if filename not in _loaded_filenames:
        _loaded_filenames.append(filename)

    return len(new_chunks)


def reset() -> None:
    """Clear the index and all loaded files."""
    global _index, _chunks, _loaded_filenames
    _index = None
    _chunks = []
    _loaded_filenames = []


def query(question: str, top_k: int = 3) -> Tuple[List[str], bool]:
    """
    Retrieve the most relevant chunks for a question.

    Args:
        question: Natural language question
        top_k: Number of chunks to retrieve

    Returns:
        (list of relevant chunk strings, is_pdf_loaded bool)
    """
    if _index is None or not _chunks:
        return [], False

    q_embedding = np.array(_embedder.encode([question]), dtype=np.float32)
    distances, indices = _index.search(q_embedding, min(top_k, len(_chunks)))

    retrieved = [_chunks[i] for i in indices[0] if i < len(_chunks)]
    return retrieved, True


def get_status() -> dict:
    """Return current RAG index status."""
    return {
        "loaded": _index is not None,
        "filenames": _loaded_filenames,
        "filename": _loaded_filenames[0] if _loaded_filenames else "",  # legacy compat
        "chunks": len(_chunks),
    }
