import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from common.schemas import MatchRequest, MatchResponse, MatchCandidate
from common.utils import stable_id

class Matcher:
    def __init__(self):
        self.products = pd.read_csv("data/products.csv")
        self.products["text"] = (self.products["title"].fillna("") + " " +
                                 self.products["brand"].fillna("") + " " +
                                 self.products["category"].fillna("") + " " +
                                 self.products["gtin"].fillna("").astype(str) + " " +
                                 self.products["sku"].fillna(""))
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.emb = self.vectorizer.fit_transform(self.products["text"].values)

    def match(self, req: MatchRequest) -> MatchResponse:
        qv = self.vectorizer.transform([req.query])
        sims = cosine_similarity(qv, self.emb).ravel()
        top = sims.argsort()[::-1][:req.k]
        results = [
            MatchCandidate(product_id=self.products.iloc[i]["product_id"], score=float(sims[i]))
            for i in top
        ]
        return MatchResponse(query=req.query, results=results)
