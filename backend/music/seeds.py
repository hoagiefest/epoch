"""Deterministic seeds: the same moment doesn't produce different results."""
import hashlib
import random
from astronomy.models import CelestialRequest
from astronomy.service import resolve_timestamp

PRESET_VERSION = 1

def make_seed(request: CelestialRequest, purpose: str, variation: int = 0) -> int:
    """A seed that depends only on the moment, place, mode, preset version, variation and purpose."""
    timestamp = resolve_timestamp(request)
    text = f"{timestamp.isoformat()}|{request.latitude}|{request.longitude}|{request.mode}|{PRESET_VERSION}|{variation}|{purpose}"
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big")

def make_rng(request: CelestialRequest, purpose: str, variation: int = 0) -> random.Random:
    """A random generator seeded from the moment."""
    return random.Random(make_seed(request, purpose, variation))
