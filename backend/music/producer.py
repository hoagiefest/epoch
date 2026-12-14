"""The producer polishes the sky's raw pattern so most dates can sound good"""

def shift_octave(note: str, octaves: int) -> str:
    name = note.rstrip("0123456789")
    octave = int(note[len(name):])
    return f"{name}{octave + octaves}"