"""Relationships between every pair of bodies: separation plus strength at each angle of interest."""
from itertools import combinations
from astronomy.angles import angular_separation, relationship_strength
from astronomy.models import CelestialBodyState, CelestialRelationship

RELATIONSHIP_ANGLES = (0, 60, 90, 120, 180)


def build_relationships(bodies: list[CelestialBodyState]) -> list[CelestialRelationship]:
    """One CelestialRelationship for every pair of bodies."""
    relationships = []
    for body_a, body_b in combinations(bodies, 2):
        separation = angular_separation(body_a.longitude, body_b.longitude)
        strengths = {
            angle: relationship_strength(separation, angle) for angle in RELATIONSHIP_ANGLES
        }
        relationships.append(
            CelestialRelationship(
                body_a=body_a.name,
                body_b=body_b.name,
                separation=separation,
                strengths=strengths,
            )
        )
    return relationships