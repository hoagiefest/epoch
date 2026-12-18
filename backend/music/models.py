"""Musical decisions made from the sky."""
from dataclasses import dataclass

@dataclass(frozen=True)
class MusicalSetting:
    key: str
    scale: str
    tempo: float

@dataclass(frozen=True)
class BassStep:
    notes: tuple[str, ...] = ()
    accent: float = 0.0
    slide: float = 0.0
    ghost: bool = False
    tension: float = 0.0

@dataclass(frozen=True)
class Groove:
    rhythm: str
    octave_shape: str
    turnaround: str

@dataclass(frozen=True)
class Style:
    name: str
    modes: tuple[str, ...]
    tempo_slowest: float
    tempo_fastest: float
    bass_sound: str
    duck_level: float
    drums: str

@dataclass(frozen=True)
class Composition:
    setting: MusicalSetting
    bass: list[list[BassStep]]
    bass_sound: str
    duck_level: float
    drums: dict[str, list[list[bool]]]
    section: str
    sweep: bool

