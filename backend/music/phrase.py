"""Phrases: several bars spread across one day, from the same musical setting."""
import datetime
from dataclasses import replace
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.models import BassStep, Groove, MusicalSetting
from music.producer import produce
from music.sequencer import build_bass_pattern

PHRASE_BARS = 8
MINUTES_PER_DAY = 24 * 60

def bar_request(request: CelestialRequest, bar: int) -> CelestialRequest:
    minutes = bar * MINUTES_PER_DAY // PHRASE_BARS
    return replace(request, time=datetime.time(minutes // 60, minutes % 60))

def build_phrase(request: CelestialRequest, setting: MusicalSetting, groove: Groove, kicks: list[bool]) -> list[list[BassStep]]:
    bars = []
    for bar in range(PHRASE_BARS):
        state = calculate_celestial_state(bar_request(request, bar))
        bars.append(produce(build_bass_pattern(state, setting), setting, groove, kicks))
    return bars