from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from common.schemas import MatchRequest, MatchResponse, SentimentSummary, ForecastResult
from gateway.services import matcher_client, sentiment_client, pricing_client

router = APIRouter(prefix="/api")

@router.post("/match", response_model=MatchResponse)
def match(req: MatchRequest):
    return matcher_client.match(req)

@router.get("/sentiment/{product_id}", response_model=SentimentSummary)
def sentiment(product_id: str):
    return sentiment_client.summarize(product_id)

@router.get("/forecast/{product_id}", response_model=ForecastResult)
def forecast(product_id: str, retailer: str, horizon_hours: int = 24):
    return pricing_client.forecast(product_id, retailer, horizon_hours)
