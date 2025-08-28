from sentiment.pipeline import SentimentPipeline

def test_sentiment_summary():
    sp = SentimentPipeline()
    s = sp.summarize("p1")
    assert s.n_reviews >= 1
    assert 0.0 <= s.sentiment <= 1.0
