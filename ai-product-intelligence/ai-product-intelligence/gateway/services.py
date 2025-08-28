# Inproc "clients" that call local modules (for demo). In prod, switch to gRPC/HTTP.
from matcher.engine import Matcher
from sentiment.pipeline import SentimentPipeline
from pricing.engine import PriceEngine

matcher_client = Matcher()
sentiment_client = SentimentPipeline()
pricing_client = PriceEngine()
