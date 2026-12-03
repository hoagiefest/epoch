from fastapi import FastAPI
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.mapping import map_setting
from music.models import MusicalSetting

app = FastAPI(title="Epoch")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/setting")
def setting(date: datetime.date, time: datetime.time | None = None) -> MusicalSetting:
    request = CelestialRequest(date=date, time=time)
    state = calculate_celestial_state(request)
    return map_setting(state)