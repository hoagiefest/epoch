"""The sky is a sequencer with 16 steps around the sky, starting at the Sun."""
from astronomy.angles import normalize_angle
from astronomy.models import CelestialState
from music.models import BassStep, MusicalSetting
from music.scales import note_for_degree

STEPS = 16
DEGREES_PER_STEP = 360 / STEPS
BODY_DEGREES = {
    "Sun": 1,
    "Moon": 5,
    "Mercury": 2,
    "Venus": 3,
    "Mars": 4,
    "Jupiter": 6,
    "Saturn": 7,
    "Uranus": 8,
    "Neptune": 12,
}
BASS_OCTAVE = 2

def step_for_longitude(longitude: float, sun_longitude: float) -> int:
    """Which step (0-15) a body lands on, counted forward from the Sun's step."""
    offset = normalize_angle(longitude - sun_longitude)
    return int(offset // DEGREES_PER_STEP) % STEPS

def build_bass_pattern(state: CelestialState, setting: MusicalSetting) -> list[BassStep]:
    """The 16-step bassline where each body plays its scale degree on its step and empty steps are rests."""
    bodies = {body.name: body for body in state.bodies}
    sun_longitude = bodies["Sun"].longitude
    steps = [[] for _ in range(STEPS)]
    for body in state.bodies:
        step = step_for_longitude(body.longitude, sun_longitude)
        note = note_for_degree(setting.key, setting.scale, BODY_DEGREES[body.name], BASS_OCTAVE)
        steps[step].append(note)
    return [BassStep(tuple(notes)) for notes in steps]