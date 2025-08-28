import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from common.schemas import SentimentSummary
from collections import Counter

class SentimentPipeline:
    def __init__(self):
        self.df = pd.read_csv("data/reviews.csv", parse_dates=["ts"])
        # Generate pseudo labels: rating >= 3.5 => positive
        self.df["label"] = (self.df["rating"] >= 3.5).astype(int)
        X_train, X_test, y_train, y_test = train_test_split(
            self.df["text"], self.df["label"], test_size=0.2, random_state=42
        )
        self.clf = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1,2), min_df=1)),
            ("logreg", LogisticRegression(max_iter=200)),
        ])
        self.clf.fit(X_train, y_train)

    def summarize(self, product_id: str) -> SentimentSummary:
        sub = self.df[self.df["product_id"] == product_id]
        if sub.empty:
            return SentimentSummary(
                product_id=product_id, n_reviews=0, avg_rating=0.0,
                sentiment=0.0, pros=[], cons=[], summary="No reviews found."
            )
        proba = self.clf.predict_proba(sub["text"])[:,1]
        sentiment = float(proba.mean()) if len(proba) else 0.0
        avg_rating = float(sub["rating"].mean())

        # naive keyphrase extraction: top frequent unigrams (toy demo)
        tokens = []
        for t in sub["text"].dropna().astype(str):
            tokens.extend([w.lower() for w in t.split() if len(w) > 3])
        common = [w for w,_ in Counter(tokens).most_common(12)]
        pros = [w for w in common[:6]]
        cons = [w for w in common[6:12]]

        # tiny summary
        summary = f"{len(sub)} reviews; avg rating {avg_rating:.1f}. Sentiment {sentiment:.2f}."
        return SentimentSummary(
            product_id=product_id,
            n_reviews=int(len(sub)),
            avg_rating=avg_rating,
            sentiment=sentiment,
            pros=pros,
            cons=cons,
            summary=summary,
        )
