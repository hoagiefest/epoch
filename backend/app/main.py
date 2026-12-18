from fastapi import FastAPI, HTTPException
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.mapping import map_setting
from music.models import Composition
from music.groove import pick_groove
from music.styles import DEFAULT_STYLE, STYLES
from fastapi.middleware.cors import CORSMiddleware
from music.phrase import PHRASE_BARS, build_phrase
from music.drums import drum_hits, repeat_bars
from music.arrangement import SECTIONS, arrange_bass, arrange_drums, pick_section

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
    groove = pick_groove(state, request)
    drums = drum_hits(chosen.drums)
    section = pick_section(state)
    recipe = SECTIONS[section]
    return Composition(
        setting=setting,
        bass=arrange_bass(build_phrase(request, setting, groove, drums["kick"]), recipe),
        bass_sound=chosen.bass_sound,
        duck_level=chosen.duck_level,
        drums=arrange_drums(repeat_bars(drums, PHRASE_BARS), recipe),
        section=section,
        sweep=recipe.sweep,
    )