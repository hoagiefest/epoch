"""The producer polishes the sky's raw pattern so most dates can sound good"""
from dataclasses import replace
from music.mapping import NOTE_NAMES
from music.groove import OCTAVE_SHAPES, RHYTHMS
from music.models import BassStep, Groove, MusicalSetting

LOWEST_ROOT = "E"
MAX_LEAP = 7
OCTAVE = 12
KICK_EVERY = 4
ACCENT_THRESHOLD = 0.5
MAX_ACCENTS = 4
STEPS_PER_BEAT = 4
LAST_BEAT_START = 12

def split_note(note: str) -> tuple[str, int]:
    name = note.rstrip("0123456789")
    return name, int(note[len(name):])

def shift_octave(note: str, octaves: int) -> str:
    name, octave = split_note(note)
    return f"{name}{octave + octaves}"

def pitch(note: str) -> int:
    name, octave = split_note(note)
    return octave * 12 + NOTE_NAMES.index(name)

def shift_step(step: BassStep, octaves: int) -> BassStep:
    return replace(step, notes=tuple(shift_octave(note, octaves) for note in step.notes))

def steady_register(pattern: list[BassStep], setting: MusicalSetting) -> list[BassStep]:
    below_lowest = NOTE_NAMES.index(setting.key) < NOTE_NAMES.index(LOWEST_ROOT)
    octaves = 1 if below_lowest else 0
    return [shift_step(step, octaves) for step in pattern]

def fold_step(step: BassStep, previous: int) -> BassStep:
    leap = pitch(step.notes[0]) - previous
    if abs(leap) <= MAX_LEAP or abs(leap) == OCTAVE:
        return step
    return shift_step(step, -1 if leap > 0 else 1)

def fold_leaps(pattern: list[BassStep]) -> list[BassStep]:
    folded = [pattern[0]]
    for step in pattern[1:]:
        if not step.ghost:
            step = fold_step(step, pitch(folded[-1].notes[0]))
        folded.append(step)
    return folded

def clear_kick_ghosts(pattern: list[BassStep], kicks: list[bool]) -> list[BassStep]:
    return [BassStep() if step.ghost and kick else step for step, kick in zip(pattern, kicks)]

def switch_accents(pattern: list[BassStep]) -> list[BassStep]:
    return [replace(step, accent=1.0 if step.accent >= ACCENT_THRESHOLD else 0.0) for step in pattern]

def cap_accents(pattern: list[BassStep]) -> list[BassStep]:
    by_strength = sorted(range(len(pattern)), key=lambda index: pattern[index].accent, reverse=True)
    keep = by_strength[:MAX_ACCENTS]
    return [step if index in keep else replace(step, accent=0.0) for index, step in enumerate(pattern)]

def groove_step(step: BassStep, index: int, groove: Groove) -> BassStep:
    position = index % STEPS_PER_BEAT
    if not step.ghost or position == 0:
        return step
    slot = position - 1
    sounds = RHYTHMS[groove.rhythm][slot]
    if index >= LAST_BEAT_START and groove.turnaround == "fill":
        sounds = True
    if index >= LAST_BEAT_START and groove.turnaround == "breath":
        sounds = False
    if not sounds:
        return BassStep()
    return shift_step(step, OCTAVE_SHAPES[groove.octave_shape][slot])

def apply_groove(pattern: list[BassStep], groove: Groove) -> list[BassStep]:
    return [groove_step(step, index, groove) for index, step in enumerate(pattern)]

def produce(pattern: list[BassStep], setting: MusicalSetting, groove: Groove, kicks: list[bool]) -> list[BassStep]:
    pattern = steady_register(pattern, setting)
    pattern = fold_leaps(pattern)
    pattern = apply_groove(pattern, groove)
    pattern = clear_kick_ghosts(pattern, kicks)
    pattern = cap_accents(pattern)
    pattern = switch_accents(pattern)
    return pattern