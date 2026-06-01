"""
sentiment.py — HuggingFace DistilBERT sentiment analysis service.

Uses: distilbert-base-uncased-finetuned-sst-2-english
Downloads ~268MB on first run, then cached locally.
"""

from transformers import pipeline

# ── Model initialisation (loaded once at import time) ─────────────────────────
# Using device=-1 to force CPU (no GPU required)
_sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english",
    device=-1,
)

# ── Mappings ──────────────────────────────────────────────────────────────────
_LABEL_META = {
    "POSITIVE": {"emoji": "😊", "color": "#22c55e"},   # green-500
    "NEGATIVE": {"emoji": "😟", "color": "#ef4444"},   # red-500
}
_DEFAULT_META = {"emoji": "😐", "color": "#6b7280"}    # gray-500


def analyse(text: str) -> dict:
    """
    Run DistilBERT sentiment analysis on a text string.

    Returns:
        {
            "label":  "POSITIVE" | "NEGATIVE",
            "score":  float (0.0–1.0 confidence),
            "emoji":  str,
            "color":  str (CSS hex),
        }
    """
    # Truncate to 512 tokens to stay within DistilBERT limits
    truncated = text[:512]
    result = _sentiment_pipeline(truncated)[0]
    label = result["label"]
    score = round(result["score"], 4)

    meta = _LABEL_META.get(label, _DEFAULT_META)
    return {
        "label": label,
        "score": score,
        "emoji": meta["emoji"],
        "color": meta["color"],
    }
