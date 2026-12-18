"""Arrangement: which section of a track the day's sky sounds like."""
from astronomy.models import CelestialState
from music.sequencer import TENSE_ANGLES
from dataclasses import dataclass
from music.models import BassStep

BUSY_THRESHOLD = 6.0
TENSION_MEDIAN = 0.31

@dataclass(frozen=True)
class Section:
    kick: bool
    snare: bool
    ghosts: bool

SECTIONS = {
    "intro": Section(kick=True, snare=False, ghosts=False),
    "breakdown": Section(kick=False, snare=True, ghosts=False),
    "build": Section(kick=True, snare=True, ghosts=True),
    "peak": Section(kick=True, snare=True, ghosts=True),
}

def busyness(state: CelestialState) -> float:
    return sum(max(relationship.strengths.values()) for relationship in state.relationships)

def tension_share(state: CelestialState) -> float:
    total = busyness(state)
    if total == 0:
        return 0.0
    tense = sum(max(relationship.strengths[angle] for angle in TENSE_ANGLES) for relationship in state.relationships)
    return tense / total

def pick_section(state: CelestialState) -> str:
    busy = busyness(state) >= BUSY_THRESHOLD
    tense = tension_share(state) >= TENSION_MEDIAN
    if busy and tense:
        return "peak"
    if busy:
        return "build"
    if tense:
        return "breakdown"
    return "intro"

def arrange_drums(drums: dict[str, list[bool]], section: Section) -> dict[str, list[bool]]:
    playing = {"kick": section.kick, "snare": section.snare}
    return {voice: hits if playing.get(voice, True) else [False] * len(hits) for voice, hits in drums.items()}

def arrange_bass(bars: list[list[BassStep]], section: Section) -> list[list[BassStep]]:
    if section.ghosts:
        return bars
    return [[BassStep() if step.ghost else step for step in bar] for bar in bars]
