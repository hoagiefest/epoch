"""Turn a CelestialState into musical decisions."""
from astronomy.angles import angular_separation, normalize_angle
from astronomy.models import CelestialState
from music.models import MusicalSetting

NOTE_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
DEGREES_PER_KEY = 30
MODES = ("Locrian", "Phrygian", "Aeolian", "Dorian", "Mixolydian", "Ionian", "Lydian")
TECHNO_MODES = ("Locrian", "Phrygian", "Aeolian", "Dorian")
MOON_SPEED_SLOWEST = 11.8
MOON_SPEED_FASTEST = 15.4
TEMPO_SLOWEST = 138.0
TEMPO_FASTEST = 152.0

def key_from_sun(longitude: float) -> str:
    """The Sun's 30° slice of the sky picks the root note; 0° (March equinox) is C."""
    index = int(normalize_angle(longitude) // DEGREES_PER_KEY)
    return NOTE_NAMES[index]

def scale_from_moon_phase(separation: float) -> str:
    """Moon phase picks the mode: new moon (0°) is darkest, full moon (180°) brightest."""
    fullness = separation / 180
    index = int(fullness * len(TECHNO_MODES))
    index = min(index, len(TECHNO_MODES) - 1)
    return TECHNO_MODES[index]

def tempo_from_moon_speed(speed: float) -> float:
    """Moon's speed slides the tempo between TEMPO_SLOWEST and TEMPO_FASTEST."""
    fraction = (speed - MOON_SPEED_SLOWEST) / (MOON_SPEED_FASTEST - MOON_SPEED_SLOWEST)
    fraction = max(0.0, min(fraction, 1.0))
    tempo = TEMPO_SLOWEST + fraction * (TEMPO_FASTEST - TEMPO_SLOWEST)
    return round(tempo, 1)

def map_setting(state: CelestialState) -> MusicalSetting:
    """The musical setting for a sky: Sun picks the key, Moon picks scale and tempo."""
    bodies = {body.name: body for body in state.bodies}
    sun = bodies["Sun"]
    moon = bodies["Moon"]
    phase = angular_separation(sun.longitude, moon.longitude)
    return MusicalSetting(
        key=key_from_sun(sun.longitude),
        scale=scale_from_moon_phase(phase),
        tempo=tempo_from_moon_speed(moon.angular_velocity),
    )
