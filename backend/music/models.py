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

@dataclass(frozen=True)
class Groove:
    rhythm: str
    octave_shape: str
    turnaround: str

@dataclass(frozen=True)
class Composition:
    setting: MusicalSetting
    bass: list[BassStep]