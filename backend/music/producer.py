"""The producer polishes the sky's raw pattern so most dates can sound good"""
from dataclasses import replace
from music.mapping import NOTE_NAMES
from music.models import BassStep, MusicalSetting

LOWEST_ROOT = "E"

def split_note(note: str) -> tuple[str, int]:
    name = note.rstrip("0123456789")
    return name, int(note[len(name):])

def shift_octave(note: str, octaves: int) -> str:
    name, octave = split_note(note)
    return f"{name}{octave + octaves}"

def pitch(note: str) -> int:
    name, octave = split_note(note)
    return octave * 12 + NOTE_NAMES.index(name)

def steady_register(pattern: list[BassStep], setting: MusicalSetting) -> list[BassStep]:
    below_lowest = NOTE_NAMES.index(setting.key) < NOTE_NAMES.index(LOWEST_ROOT)
    octaves = 1 if below_lowest else 0
    return [replace(step, notes=tuple(shift_octave(note, octaves) for note in step.notes)) for step in pattern]

def produce(pattern: list[BassStep], setting: MusicalSetting) -> list[BassStep]:
    return steady_register(pattern, setting)

