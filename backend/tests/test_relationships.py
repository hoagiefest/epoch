from astronomy.models import CelestialBodyState
from astronomy.relationships import RELATIONSHIP_ANGLES, build_relationships

def make_body(name, longitude):
    return CelestialBodyState(name=name, longitude=longitude, latitude=0.0, distance=1.0)

def test_build_relationships_makes_one_per_pair():
    bodies = [make_body("A", 0), make_body("B", 90), make_body("C", 180)]
    relationships = build_relationships(bodies)
    pairs = [(r.body_a, r.body_b) for r in relationships]
    assert pairs == [("A", "B"), ("A", "C"), ("B", "C")]

def test_build_relationships_scores_every_angle():
    bodies = [make_body("A", 355), make_body("B", 85)]
    relationship = build_relationships(bodies)[0]
    assert relationship.separation == 90
    assert set(relationship.strengths) == set(RELATIONSHIP_ANGLES)
    assert relationship.strengths[90] == 1.0
    assert relationship.strengths[60] == 0.0
