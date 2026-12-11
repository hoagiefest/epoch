from fastapi import FastAPI
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.mapping import map_setting
from music.models import Composition, MusicalSetting
from music.sequencer import build_bass_pattern

app = FastAPI(title="Epoch")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/setting")
def setting(date: datetime.date, time: datetime.time | None = None) -> MusicalSetting:
    request = CelestialRequest(date=date, time=time)
    state = calculate_celestial_state(request)
    return map_setting(state)

@app.get("/api/composition")
def composition(date: datetime.date, time: datetime.time | None = None) -> Composition:
    request = CelestialRequest(date=date, time=time)
    state = calculate_celestial_state(request)
    setting = map_setting(state)
    return Composition(setting=setting, bass=build_bass_pattern(state, setting))