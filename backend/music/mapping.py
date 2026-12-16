"""Turn a CelestialState into musical decisions."""
from astronomy.angles import angular_separation, normalize_angle
from astronomy.models import CelestialState
from music.models import MusicalSetting, Style
from music.styles import DEFAULT_STYLE, STYLES

NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
DEGREES_PER_KEY = 30
MODES = ("Locrian", "Phrygian", "Aeolian", "Dorian", "Mixolydian", "Ionian", "Lydian")
MOON_SPEED_SLOWEST = 11.8
MOON_SPEED_FASTEST = 15.4
FIFTH = 7

def key_from_moon(longitude: float) -> str:
    """The Moon's 30 deg slice determines root, walking the circle of fifths. 0 deg is C."""
    slice_index = int(normalize_angle(longitude) // DEGREES_PER_KEY) % len(NOTE_NAMES)
    return NOTE_NAMES[(slice_index * FIFTH) % len(NOTE_NAMES)]

def scale_from_moon_phase(separation: float, modes: tuple[str, ...]) -> str:
    """Moon phase picks the mode: new moon (0°) is darkest, full moon (180°) brightest."""
    fullness = separation / 180
    index = int(fullness * len(modes))
    index = min(index, len(modes) - 1)
    return modes[index]

def tempo_from_moon_speed(speed: float, slowest: float, fastest: float) -> float:
    """Moon's speed slides the tempo between slowest and fastest."""
    fraction = (speed - MOON_SPEED_SLOWEST) / (MOON_SPEED_FASTEST - MOON_SPEED_SLOWEST)
    fraction = max(0.0, min(fraction, 1.0))
    tempo = slowest + fraction * (fastest - slowest)
    return round(tempo, 1)

def map_setting(state: CelestialState, style: Style = STYLES[DEFAULT_STYLE]) -> MusicalSetting:
    """The musical setting for a sky: Moon picks key, scale, and tempo."""
    bodies = {body.name: body for body in state.bodies}
    sun = bodies["Sun"]
    moon = bodies["Moon"]
    phase = angular_separation(sun.longitude, moon.longitude)
    return MusicalSetting(
        key=key_from_moon(moon.longitude),
        scale=scale_from_moon_phase(phase, style.modes),
        tempo=tempo_from_moon_speed(moon.angular_velocity, style.tempo_slowest, style.tempo_fastest),
    )
