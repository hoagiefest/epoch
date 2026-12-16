"""Scales: turn a key, scale, and degree into a note name like D#2."""
from music.mapping import NOTE_NAMES

SCALE_STEPS = {
    "Locrian": (0, 1, 3, 5, 6, 8, 10),
    "Phrygian": (0, 1, 3, 5, 7, 8, 10),
    "Aeolian": (0, 2, 3, 5, 7, 8, 10),
    "Dorian": (0, 2, 3, 5, 7, 9, 10),
    "Mixolydian": (0, 2, 4, 5, 7, 9, 10),
    "Ionian": (0, 2, 4, 5, 7, 9, 11),
    "Lydian": (0, 2, 4, 6, 7, 9, 11),
    "Harmonic minor": (0, 2, 3, 5, 7, 8, 11),
}

def note_for_degree(key: str, scale: str, degree: int, octave: int) -> str:
    """The note name for a scale degree (1 = root note)l degrees above 7 climb into higher octaves."""
    steps = SCALE_STEPS[scale]
    octaves_up, position = divmod(degree - 1, len(steps))
    semitones = NOTE_NAMES.index(key) + steps[position]
    carry, note_index = divmod(semitones, 12)
    return f"{NOTE_NAMES[note_index]}{octave + octaves_up + carry}"
