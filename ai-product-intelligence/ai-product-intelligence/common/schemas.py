from __future__ import annotations
from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Dict, Any
from datetime import datetime

class PricePoint(BaseModel):
    product_id: str
    retailer: str
    price: float
    currency: str = "USD"
    ts: datetime

    @field_validator("price")
    @classmethod
    def non_negative(cls, v):
        assert v >= 0, "price must be non-negative"
        return v

class Product(BaseModel):
    product_id: str
    title: str
    brand: Optional[str] = None
    category: Optional[str] = None
    specs: Dict[str, Any] = Field(default_factory=dict)
    images: List[str] = Field(default_factory=list)
    gtin: Optional[str] = None  # barcode if available
    sku: Optional[str] = None

class Review(BaseModel):
    review_id: str
    product_id: str
    rating: float = Field(ge=0, le=5)
    text: str
    lang: str = "en"
    verified: bool = False
    ts: datetime

class MatchRequest(BaseModel):
    query: str
    k: int = 5

class MatchCandidate(BaseModel):
    product_id: str
    score: float

class MatchResponse(BaseModel):
    query: str
    results: List[MatchCandidate]

class SentimentSummary(BaseModel):
    product_id: str
    n_reviews: int
    avg_rating: float
    sentiment: float  # 0..1
    pros: List[str]
    cons: List[str]
    summary: str

class ForecastResult(BaseModel):
    product_id: str
    retailer: str
    horizon_hours: int
    forecast: List[float]
    anomalies: List[str] = Field(default_factory=list)
