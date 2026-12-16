"""Groove cells are the ostinato"""
from astronomy.angles import normalize_angle
from astronomy.models import CelestialRequest, CelestialState
from music.models import Groove
from music.seeds import make_rng

DEGREES_PER_QUARTER = 90
DEGREES_PER_KEY_SLICE = 30
RHYTHMS = {
    "rolling": (True, True, True),
    "gallop": (True, True, False),
    "skip": (True, False, True),
    "offbeat": (False, True, False),
}
OCTAVE_SHAPES = {
    "flat": (0, 0, 0),
    "bounce": (0, 1, 0),
    "lift": (0, 0, 1),
    "peak": (1, 0, 1),
}
TURNAROUNDS = ("none", "fill", "breath")

def longitude_of(state: CelestialState, name: str) -> float:
    bodies = {body.name: body for body in state.bodies}
    return normalize_angle(bodies[name].longitude)

def pick_rhythm(state: CelestialState) -> str:
    quarter = int(longitude_of(state, "Moon") // DEGREES_PER_QUARTER) % len(RHYTHMS)
    return list(RHYTHMS)[quarter]

def pick_octave_shape(state: CelestialState) -> str:
    key_slice = int(longitude_of(state, "Sun") // DEGREES_PER_KEY_SLICE)
    return list(OCTAVE_SHAPES)[key_slice % len(OCTAVE_SHAPES)]

def pick_turnaround(request: CelestialRequest) -> str:
    return make_rng(request, "turnaround").choice(TURNAROUNDS)

def pick_groove(state: CelestialState, request: CelestialRequest) -> Groove:
    return Groove(
        rhythm=pick_rhythm(state),
        octave_shape=pick_octave_shape(state),
        turnaround=pick_turnaround(request),
    )