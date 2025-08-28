import pandas as pd
import numpy as np
from common.schemas import ForecastResult

def ewma_forecast(series, horizon=24, alpha=0.5):
    # simple exponential smoothing
    level = series.iloc[0]
    for x in series.iloc[1:]:
        level = alpha * x + (1 - alpha) * level
    return [float(level) for _ in range(horizon)]

def detect_anomalies(series):
    # IQR-based anomaly detection
    q1, q3 = series.quantile(0.25), series.quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - 1.5*iqr, q3 + 1.5*iqr
    anomalies = series[(series < lower) | (series > upper)]
    return [f"{ts.isoformat()}={val}" for ts, val in anomalies.items()]

class PriceEngine:
    def __init__(self):
        self.df = pd.read_csv("data/prices.csv", parse_dates=["ts"])

    def forecast(self, product_id: str, retailer: str, horizon_hours: int = 24) -> ForecastResult:
        sub = self.df[(self.df["product_id"] == product_id) & (self.df["retailer"] == retailer)]
        if sub.empty:
            return ForecastResult(product_id=product_id, retailer=retailer, horizon_hours=horizon_hours, forecast=[], anomalies=[])
        series = sub.set_index("ts")["price"].sort_index()
        forecast = ewma_forecast(series, horizon=horizon_hours, alpha=0.6)
        anomalies = detect_anomalies(series)
        return ForecastResult(
            product_id=product_id, retailer=retailer, horizon_hours=horizon_hours,
            forecast=forecast, anomalies=anomalies
        )
