"""Angle helpers for positions on the ecliptic circle"""

import math

TOLERANCE = 8.0


def normalize_angle(degrees: float) -> float:
    """Wrap any angle into the range [0, 360) degrees."""
    return degrees % 360


def angular_separation(a: float, b: float) -> float:
    """Shortest distance between two angles around the circle in [0, 180]."""
    difference = normalize_angle(a - b)
    return min(difference, 360 - difference)


def relationship_strength(separation: float, target: float, tolerance: float = TOLERANCE) -> float:
    """How close separation is to target: 1.0 exactly on it, easing to 0.0 at tolerance."""
    distance = abs(separation - target)
    if distance >= tolerance:
        return 0.0
    return (1 + math.cos(math.pi * distance / tolerance)) / 2

def signed_difference(a: float, b: float) -> float:
    """Short-way distance from b to a: positive is forward, negative is backward, in (-180, 180]."""
    difference = normalize_angle(a - b)
    if difference > 180:
        difference -= 360
    return difference