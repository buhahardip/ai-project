from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.responses import ORJSONResponse
from pydantic import BaseModel
from common.schemas import MatchRequest, MatchResponse, SentimentSummary, ForecastResult
from gateway.security import verify_token
from gateway.routes import router as api_router

app = FastAPI(
    title="AI Product Intelligence Gateway",
    version="0.1.0",
    default_response_class=ORJSONResponse,
)

@app.get("/health")
def health():
    return {"status": "ok"}

# Secure all API routes via token dependency
app.include_router(api_router, dependencies=[Depends(verify_token)])
