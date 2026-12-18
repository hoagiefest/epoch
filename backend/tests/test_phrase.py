import datetime
from astronomy.models import CelestialRequest
from music.phrase import PHRASE_BARS, bar_request
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_the_bars_spread_across_the_one_day():
    request = CelestialRequest(date=datetime.date(2026, 9, 2))
    assert bar_request(request, 0).time == datetime.time(0, 0)
    assert bar_request(request, 4).time == datetime.time(12, 0)
    assert bar_request(request, 7).date == datetime.date(2026, 9, 2)

def test_a_composition_is_a_phrase_of_eight_bars():
    bass = client.get("/api/composition", params={"date": "2026-09-02"}).json()["bass"]
    assert len(bass) == PHRASE_BARS
    assert all(len(bar) == 16 for bar in bass)