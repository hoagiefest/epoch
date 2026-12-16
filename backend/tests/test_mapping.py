from music.mapping import key_from_moon, map_setting, scale_from_moon_phase, tempo_from_moon_speed
import datetime
from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state
from music.models import MusicalSetting
from music.styles import STYLES

HARD_TECHNO = STYLES["hard_techno"]

def test_key_from_moon_walks_the_circle_of_fifths():
    assert key_from_moon(0) == "C"
    assert key_from_moon(29.9) == "C"
    assert key_from_moon(30) == "G"
    assert key_from_moon(60) == "D"
    assert key_from_moon(90) == "A"
    assert key_from_moon(359.9) == "F"

def test_scale_from_moon_phase_runs_through_the_dark_modes():
    assert scale_from_moon_phase(0, HARD_TECHNO.modes) == "Locrian"
    assert scale_from_moon_phase(44.9, HARD_TECHNO.modes) == "Locrian"
    assert scale_from_moon_phase(45, HARD_TECHNO.modes) == "Phrygian"
    assert scale_from_moon_phase(90, HARD_TECHNO.modes) == "Aeolian"
    assert scale_from_moon_phase(135, HARD_TECHNO.modes) == "Dorian"
    assert scale_from_moon_phase(180, HARD_TECHNO.modes) == "Dorian"

def test_tempo_from_moon_speed_slides_across_the_range():
    assert tempo_from_moon_speed(11.8, 138.0, 152.0) == 138.0
    assert tempo_from_moon_speed(15.4, 138.0, 152.0) == 152.0
    assert tempo_from_moon_speed(13.6, 138.0, 152.0) == 145.0
    assert tempo_from_moon_speed(13.9272, 138.0, 152.0) == 146.3

def test_tempo_from_moon_speed_stays_in_range():
    assert tempo_from_moon_speed(10.0, 138.0, 152.0) == 138.0
    assert tempo_from_moon_speed(20.0, 138.0, 152.0) == 152.0

def test_map_setting_for_2_september_2026():
    state = calculate_celestial_state(CelestialRequest(date=datetime.date(2026, 9, 2)))
    assert map_setting(state) == MusicalSetting(key="G", scale="Aeolian", tempo=146.3)

def test_map_setting_follows_the_style():
    state = calculate_celestial_state(CelestialRequest(date=datetime.date(2026, 9, 2)))
    assert map_setting(state, STYLES["tech_house"]) == MusicalSetting(key="G", scale="Dorian", tempo=129.5)
    assert map_setting(state, STYLES["dubstep"]) == MusicalSetting(key="G", scale="Aeolian", tempo=140.0)