"""Groove cells are the ostinato"""

RHYTHMS = {
    "rolling": (True, True, True),
    "gallop": (True, True, False),
    "skip": (True, False, True),
    "offbeat": (False, True, False),
}
OCTAVE_SHAPES = {
    "flat": (0, 0, 0),
    "bounce": (0, 1, 0),
    "lift": (0, 0, 1),
    "peak": (1, 0, 1),
}
TURNAROUNDS = ("none", "fill", "breath")