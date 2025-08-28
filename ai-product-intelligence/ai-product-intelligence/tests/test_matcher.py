from matcher.engine import Matcher
from common.schemas import MatchRequest

def test_match_returns_results():
    m = Matcher()
    resp = m.match(MatchRequest(query="Acme XPhone 12 256GB", k=3))
    assert len(resp.results) > 0
