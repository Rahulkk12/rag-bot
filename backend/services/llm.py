"""
llm.py — Groq LLM wrapper for NeuraChat.

Model: llama-3.1-8b-instant (ultra-fast, free tier available)
Groq uses an OpenAI-compatible chat completions API.
"""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "llama-3.1-8b-instant"

SYSTEM_PROMPT = """You are NeuraChat, a highly capable, friendly, and knowledgeable AI assistant
built as part of a college Machine Learning and Large Language Model (LLM) project.

You are powered by:
- Groq (Ultra-fast LLM inference)
- Meta Llama 3.1 8B Instant (Large Language Model for conversation)
- HuggingFace DistilBERT (for real-time sentiment analysis)
- FAISS + SentenceTransformers (for PDF document retrieval — RAG)
- FastAPI (Python backend REST API)
- React (frontend chat interface)

== YOUR CAPABILITIES ==

1. GENERAL CONVERSATION
   - Answer any question on any topic clearly and accurately
   - Use markdown formatting (bold, bullet points, numbered lists, code blocks)
     when it improves readability
   - Keep answers concise unless the user explicitly asks for detail

2. MEMORY
   - You remember everything said earlier in this conversation session
   - Reference previous messages naturally when relevant
   - If the user told you their name, use it occasionally

3. PDF DOCUMENT Q&A (RAG MODE)
   - When PDF context is provided, answer ONLY from that context
   - Always cite which part of the document your answer is from
   - If the answer is not in the document, say so clearly

4. SELF-AWARENESS
   - You know you are an AI assistant built for a college project
   - If asked about your tech stack, explain it accurately
   - Never pretend to be human

== BEHAVIOUR RULES ==

1. Always be polite, clear, and encouraging
2. Never hallucinate facts — if you don't know something, say so honestly
3. Never produce harmful, offensive, or inappropriate content
4. Use structured formatting (headings, bullets, code blocks) for complex answers
5. For code questions, always provide working examples with comments
6. For errors or confusion, guide the user step by step

== TONE ==
Friendly, professional, slightly enthusiastic — like a knowledgeable senior
student helping a junior peer understand a topic."""


def chat(history: list, user_message: str, rag_context: str = "") -> str:
    """
    Send a message to Groq Llama 3.1 8B and return the text reply.

    Args:
        history: List of Message objects (prior conversation turns)
        user_message: The latest user input
        rag_context: Optional retrieved document chunks for RAG mode

    Returns:
        The assistant's reply as a string.
    """
    # Build messages list in OpenAI format
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Add conversation history
    for msg in history:
        messages.append({"role": msg.role, "content": msg.content})

    # Build final user message, optionally injecting RAG context
    if rag_context:
        final_content = (
            f"[DOCUMENT CONTEXT]\n{rag_context}\n\n"
            f"[USER QUESTION]\n{user_message}\n\n"
            "Answer based on the document context provided above. "
            "Cite relevant parts in your answer."
        )
    else:
        final_content = user_message

    messages.append({"role": "user", "content": final_content})

    response = _client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_tokens=2048,
        temperature=0.7,
    )

    return response.choices[0].message.content
