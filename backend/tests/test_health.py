from fastapi.testclient import TestClient
from app.main import app
import pytest
client = TestClient(app)

def test_health_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_composition_for_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    assert response.status_code == 200
    data = response.json()
    assert data["setting"] == {"key": "G", "scale": "Aeolian", "tempo": 146.3}
    assert len(data["bass"][4]) == 16
    assert data["bass"][4][0]["notes"] == ["G1"]
    assert data["bass"][4][1]["notes"] == ["A1"]
    assert data["bass"][4][3] == {"notes": ["G1"], "accent": 0.0, "slide": 0.0, "ghost": True, "tension": 0.0}
    assert data["bass"][4][9]["accent"] == 1.0

def test_composition_lifts_a_low_key_up_an_octave():
    response = client.get("/api/composition", params={"date": "2026-09-27"})
    data = response.json()
    assert data["setting"]["key"] == "C"
    assert data["bass"][4][0]["notes"] == ["C2"]
    assert data["bass"][4][7]["notes"] == ["G2"]

def test_composition_folds_big_leaps_on_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    data = response.json()
    assert data["bass"][4][9]["notes"] == ["F1"]
    assert data["bass"][4][10]["notes"] == ["D1"]
    assert data["bass"][4][11]["notes"] == ["G1"]

def test_composition_clears_ghosts_on_kick_steps_on_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    data = response.json()
    silent = {"notes": [], "accent": 0.0, "slide": 0.0, "ghost": False, "tension": 0.0}
    assert data["bass"][4][4] == silent
    assert data["bass"][4][8] == silent
    assert data["bass"][4][12]["notes"] == ["D2"]

def test_composition_switches_accents_on_or_off_on_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    accents = [step["accent"] for step in response.json()["bass"][4]]
    assert accents[9:15] == [1.0, 1.0, 0.0, 0.0, 1.0, 1.0]
    assert accents[0] == 0.0

def test_composition_plays_the_groove_cell_on_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    bass = response.json()["bass"][4]
    assert bass[6] == {"notes": ["G2"], "accent": 0.0, "slide": 0.0, "ghost": True, "tension": 0.0}
    assert bass[15]["notes"] == []

def test_styles_endpoint_lists_every_style():
    styles = client.get("/api/styles").json()
    assert len(styles) == 6
    assert styles["hard_techno"] == "Hard techno"

def test_composition_uses_the_chosen_style():
    response = client.get("/api/composition", params={"date": "2026-09-02", "style": "tech_house"})
    assert response.json()["setting"] == {"key": "G", "scale": "Dorian", "tempo": 129.5}

def test_an_unknown_style_is_rejected():
    response = client.get("/api/composition", params={"date": "2026-09-02", "style": "polka"})
    assert response.status_code == 400

def test_composition_says_which_bass_sound_to_use():
    response = client.get("/api/composition", params={"date": "2026-09-02", "style": "dubstep"})
    assert response.json()["bass_sound"] == "wobble"
    assert response.json()["duck_level"] == 0.85

def test_composition_keeps_the_raw_tension_on_2_september_2026():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    step = response.json()["bass"][4][9]
    assert step["accent"] == 1.0
    assert step["tension"] == pytest.approx(0.98, abs=0.01)

def test_the_pages_site_is_allowed_to_call_the_api():
    response = client.get("/health", headers={"Origin": "https://hoagiefest.github.io"})
    assert response.headers["access-control-allow-origin"] == "https://hoagiefest.github.io"

def test_other_sites_are_not_allowed():
    response = client.get("/health", headers={"Origin": "https://example.com"})
    assert "access-control-allow-origin" not in response.headers

def test_dubstep_sends_half_time_drums():
    response = client.get("/api/composition", params={"date": "2026-09-02", "style": "dubstep"})
    kick = response.json()["drums"]["kick"][0]
    assert [step for step, hit in enumerate(kick) if hit] == [0, 10]

def test_dubstep_keeps_ghosts_where_techno_would_clear_them():
    response = client.get("/api/composition", params={"date": "2026-09-02", "style": "dubstep"})
    bass = response.json()["bass"][4]
    assert bass[4]["notes"] == ["G1"]
    assert bass[4]["ghost"] is True

def test_2_september_2026_is_a_build_day():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    assert response.json()["section"] == "build"

def test_9_september_2026_is_a_sparse_intro():
    data = client.get("/api/composition", params={"date": "2026-09-09"}).json()
    assert data["section"] == "intro"
    assert not any(step["ghost"] for bar in data["bass"] for step in bar)
    assert not any(any(bar) for bar in data["drums"]["snare"])

def test_techno_hats_sit_on_the_offbeats():
    response = client.get("/api/composition", params={"date": "2026-09-02"})
    hat = response.json()["drums"]["hat"][0]
    assert [step for step, hit in enumerate(hat) if hit] == [2, 6, 10, 14]

def test_2_september_2026_builds_into_the_loop():
    drums = client.get("/api/composition", params={"date": "2026-09-02"}).json()["drums"]
    assert all(drums["snare"][7])
    assert not any(drums["kick"][7])

def test_only_build_days_sweep():
    build = client.get("/api/composition", params={"date": "2026-09-02"}).json()
    intro = client.get("/api/composition", params={"date": "2026-09-09"}).json()
    assert build["sweep"] is True
    assert intro["sweep"] is False
