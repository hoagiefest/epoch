"""Angle helpers for positions on the ecliptic circle"""


def normalize_angle(degrees: float) -> float:
    """Wrap any angle into the range [0, 360) degrees."""
    return degrees % 360


def angular_separation(a: float, b: float) -> float:
    """Shortest distance between two angles around the circle in [0, 180]."""
    difference = normalize_angle(a - b)
    return min(difference, 360 - difference)