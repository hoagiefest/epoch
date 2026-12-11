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

@dataclass(frozen=True)
class Composition:
    setting: MusicalSetting
    bass: list[BassStep]