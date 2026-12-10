"""The sky is a sequencer with 16 steps around the sky, starting at the Sun."""
from astronomy.angles import normalize_angle

STEPS = 16
DEGREES_PER_STEP = 360 / STEPS

def step_for_longitude(longitude: float, sun_longitude: float) -> int:
    """Which step (0-15) a body lands on, counted forward from the Sun's step."""
    offset = normalize_angle(longitude - sun_longitude)
    return int(offset // DEGREES_PER_STEP) % STEPS
