from fastapi import FastAPI, HTTPException
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.mapping import map_setting
from music.models import Composition
from music.sequencer import build_bass_pattern
from music.producer import produce
from music.groove import pick_groove
from music.styles import DEFAULT_STYLE, STYLES
from music.drums import drum_hits
from fastapi.middleware.cors import CORSMiddleware

ALLOWED_ORIGINS = ["https://hoagiefest.github.io"]
app = FastAPI(title="Epoch")
app.add_middleware(CORSMiddleware, allow_origins=ALLOWED_ORIGINS, allow_methods=["GET"])

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/styles")
def list_styles() -> dict[str, str]:
    return {key: style.name for key, style in STYLES.items()}

@app.get("/api/composition")
def composition(date: datetime.date, time: datetime.time | None = None, style: str = DEFAULT_STYLE) -> Composition:
    if style not in STYLES:
        raise HTTPException(status_code=400, detail=f"Unknown style: {style}")
    chosen = STYLES[style]
    request = CelestialRequest(date=date, time=time)
    state = calculate_celestial_state(request)
    setting = map_setting(state, chosen)
    raw_bass = build_bass_pattern(state, setting)
    groove = pick_groove(state, request)
    drums = drum_hits(chosen.drums)
    return Composition(
        setting=setting,
        bass=produce(raw_bass, setting, groove, drums["kick"]),
        bass_sound=chosen.bass_sound,
        duck_level=chosen.duck_level,
        drums=drums,
    )