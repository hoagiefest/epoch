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
    "Neptune": 5,
}
BASS_OCTAVE = 1
TENSE_ANGLES = (90, 180)
CLOSE_ANGLES = (0,)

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
        while steps[step]:
            step = (step + 1) % STEPS
        steps[step].append(body.name)
    return [make_step(state, setting, names) for names in steps]

def strongest_relationship(state: CelestialState, names: list[str], angles: tuple[int, ...]) -> float:
    """The strongest of these angles between any of these bodies and any other body (0 to 1)."""
    strongest = 0.0
    for relationship in state.relationships:
        if relationship.body_a in names or relationship.body_b in names:
            for angle in angles:
                strongest = max(strongest, relationship.strengths[angle])
    return strongest

def root_pulse(setting: MusicalSetting) -> BassStep:
    """Filler for empty steps, a quite ghost note on the root that keeps the bass rolling"""
    root = note_for_degree(setting.key, setting.scale, 1, BASS_OCTAVE)
    return BassStep(notes=(root,), ghost=True)

def make_step(state: CelestialState, setting: MusicalSetting, names: list[str]) -> BassStep:
    """One step, including the notes of the bodies on it, how hard it hits, and how much it glides."""
    if not names:
        return root_pulse(setting)
    notes = tuple(note_for_degree(setting.key, setting.scale, BODY_DEGREES[name], BASS_OCTAVE) for name in names)
    tension = strongest_relationship(state, names, TENSE_ANGLES)
    return BassStep(
        notes=notes,
        accent=tension,
        slide=strongest_relationship(state, names, CLOSE_ANGLES),
        tension = tension,
    )