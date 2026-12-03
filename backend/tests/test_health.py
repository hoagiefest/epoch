from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_setting_for_2_september_2026():
    response = client.get("/api/setting", params={"date": "2026-09-02"})
    assert response.status_code == 200
    assert response.json() == {"key": "F", "scale": "Mixolydian", "tempo": 146.3}