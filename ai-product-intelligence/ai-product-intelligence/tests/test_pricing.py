from pricing.engine import PriceEngine

def test_forecast():
    pe = PriceEngine()
    f = pe.forecast("p1", "Amazon", 8)
    assert len(f.forecast) == 8
