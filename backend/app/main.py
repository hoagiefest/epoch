from fastapi import FastAPI
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.mapping import map_setting
from music.models import Composition
from music.sequencer import build_bass_pattern
from music.producer import produce
from music.groove import pick_groove

app = FastAPI(title="Epoch")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/composition")
def composition(date: datetime.date, time: datetime.time | None = None) -> Composition:
    request = CelestialRequest(date=date, time=time)
    state = calculate_celestial_state(request)
    setting = map_setting(state)
    raw_bass = build_bass_pattern(state, setting)
    groove = pick_groove(state, request)
    return Composition(setting=setting, bass=produce(raw_bass, setting, groove))