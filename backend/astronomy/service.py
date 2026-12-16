import datetime
import functools

from skyfield.api import Loader
from astronomy.models import CelestialBodyState, CelestialRequest, CelestialState
from astronomy.angles import signed_difference
from astronomy.relationships import build_relationships
from pathlib import Path

NOON = datetime.time(12,0)
EPHEMERIS_DIR = Path(__file__).resolve().parents[2] / "data" / "ephemeris"
load = Loader(str(EPHEMERIS_DIR))

@functools.cache
def ephemeris():
    return load("de440s.bsp")

@functools.cache
def timescale():
    return load.timescale()

BODIES = {
    "Sun": "sun",
    "Moon": "moon",
    "Mercury": "mercury",
    "Venus": "venus",
    "Mars": "mars barycenter",
    "Jupiter": "jupiter barycenter",
    "Saturn": "saturn barycenter",
    "Uranus": "uranus barycenter",
    "Neptune": "neptune barycenter",
}
VELOCITY_STEP_DAYS = 0.5

def resolve_timestamp(request: CelestialRequest) -> datetime.datetime:
    chosen_time = request.time

    if chosen_time is None:
        chosen_time = NOON

    return datetime.datetime.combine(request.date, chosen_time, datetime.UTC)

def _ecliptic_longitude(earth, body, t) -> float:
    astrometric = earth.at(t).observe(body).apparent()
    _, lon, _ = astrometric.ecliptic_latlon(epoch=t)
    return float(lon.degrees)

def _angular_velocity(earth, body, t) -> float:
    before = _ecliptic_longitude(earth, body, t - VELOCITY_STEP_DAYS)
    after = _ecliptic_longitude(earth, body, t + VELOCITY_STEP_DAYS)
    return signed_difference(after, before) / (2 * VELOCITY_STEP_DAYS)

def _observe_body(name: str, earth, body, t) -> CelestialBodyState:
    astrometric = earth.at(t).observe(body).apparent()
    lat, lon, distance = astrometric.ecliptic_latlon(epoch=t)
    return CelestialBodyState(
        name=name,
        longitude=float(lon.degrees),
        latitude=float(lat.degrees),
        distance=float(distance.au),
        angular_velocity=_angular_velocity(earth, body, t),
    )

def calculate_celestial_state(request: CelestialRequest) -> CelestialState:
    timestamp = resolve_timestamp(request)

    ts = timescale()
    eph = ephemeris()
    earth = eph["earth"]
    t = ts.from_datetime(timestamp)

    bodies = []
    for name, key in BODIES.items():
        bodies.append(_observe_body(name, earth, eph[key], t))

    return CelestialState(
        timestamp=timestamp,
        reference_frame="ecliptic of date",
        ephemeris_version="de440s",
        bodies=bodies,
        relationships=build_relationships(bodies),
    )