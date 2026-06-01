"""routes/sentiment.py — POST /api/sentiment"""

from fastapi import APIRouter
from backend.models import SentimentRequest, SentimentResponse
from backend.services import sentiment as sentiment_service

router = APIRouter()


@router.post("/sentiment", response_model=SentimentResponse)
async def analyse_sentiment(req: SentimentRequest):
    """Run DistilBERT sentiment analysis on the provided text."""
    result = sentiment_service.analyse(req.text)
    return SentimentResponse(**result)
