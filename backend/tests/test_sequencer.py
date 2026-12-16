import datetime
from astronomy.models import CelestialBodyState, CelestialRelationship, CelestialState
from astronomy.relationships import RELATIONSHIP_ANGLES
from music.models import BassStep, MusicalSetting
from music.sequencer import build_bass_pattern, step_for_longitude
SETTING = MusicalSetting(key="F", scale="Mixolydian", tempo=146.3)

def make_relationship(body_a: str, body_b: str, angle: int, strength: float) -> CelestialRelationship:
    strengths = dict.fromkeys(RELATIONSHIP_ANGLES, 0.0)
    strengths[angle] = strength
    return CelestialRelationship(body_a=body_a, body_b=body_b, separation=float(angle), strengths=strengths)

def make_state(longitudes: dict[str, float], relationships: list[CelestialRelationship] | None = None) -> CelestialState:
    bodies = [
        CelestialBodyState(name=name, longitude=longitude, latitude=0.0, distance=1.0)
        for name, longitude in longitudes.items()
    ]
    return CelestialState(
        timestamp=datetime.datetime(2026, 9, 2, 12),
        reference_frame="test",
        ephemeris_version="test",
        bodies=bodies,
        relationships=relationships or [],
    )

def test_sun_is_step_zero():
    assert step_for_longitude(160, 160) == 0
    assert step_for_longitude(10, 10) == 0

def test_each_slice_is_22_5_degrees():
    assert step_for_longitude(160 + 22.4, 160) == 0
    assert step_for_longitude(160 + 22.5, 160) == 1
    assert step_for_longitude(160 + 90, 160) == 4

def test_wraps_across_zero_degrees():
    assert step_for_longitude(5, 350) == 0
    assert step_for_longitude(340, 350) == 15

def test_tiny_negative_offset_stays_in_range():
    assert step_for_longitude(-1e-15, 0) == 0

def test_pattern_has_sixteen_steps():
    pattern = build_bass_pattern(make_state({"Sun": 160}), SETTING)
    assert len(pattern) == 16

def test_sun_plays_the_root_on_step_one():
    pattern = build_bass_pattern(make_state({"Sun": 160}), SETTING)
    assert pattern[0] == BassStep(notes=("F1",))

def test_empty_steps_play_a_ghost_root():
    pattern = build_bass_pattern(make_state({"Sun": 160}), SETTING)
    assert all(step == BassStep(notes=("F1",), ghost=True) for step in pattern[1:])

def test_moon_plays_the_fifth_on_its_step():
    pattern = build_bass_pattern(make_state({"Sun": 160, "Moon": 250}), SETTING)
    assert pattern[4] == BassStep(notes=("C2",))

def test_bodies_sharing_a_step_spill_over():
    pattern = build_bass_pattern(make_state({"Sun": 160, "Mercury": 165}), SETTING)
    assert pattern[0] == BassStep(notes=("F1",))
    assert pattern[1] == BassStep(notes=("G1",))

def test_spill_over_wraps_past_the_last_step():
    pattern = build_bass_pattern(make_state({"Sun": 160, "Mars": 155, "Jupiter": 157}), SETTING)
    assert pattern[15] == BassStep(notes=("A#1",))
    assert pattern[1] == BassStep(notes=("D2",))

def test_tense_angle_accents_both_steps():
    state = make_state({"Sun": 160, "Moon": 250}, [make_relationship("Sun", "Moon", 90, 0.8)])
    pattern = build_bass_pattern(state, SETTING)
    assert pattern[0].accent == 0.8
    assert pattern[4].accent == 0.8
    assert pattern[0].tension == 0.8
    assert pattern[4].tension == 0.8

def test_conjunction_slides():
    state = make_state({"Sun": 160, "Mercury": 165}, [make_relationship("Sun", "Mercury", 0, 0.5)])
    pattern = build_bass_pattern(state, SETTING)
    assert pattern[0].slide == 0.5
    assert pattern[0].accent == 0.0

def test_ghost_steps_stay_plain():
    state = make_state({"Sun": 160, "Moon": 250}, [make_relationship("Sun", "Moon", 90, 0.8)])
    pattern = build_bass_pattern(state, SETTING)
    assert pattern[1] == BassStep(notes=("F1",), ghost=True)

def test_neptune_plays_the_fifth_in_the_main_octave():
    pattern = build_bass_pattern(make_state({"Sun": 160, "Neptune": 250}), SETTING)
    assert pattern[4] == BassStep(notes=("C2",))