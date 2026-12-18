from music.arrangement import SECTIONS, arrange_bass, arrange_drums, pick_section
from music.models import BassStep
from tests.test_sequencer import make_relationship, make_state

def sky(angle: int, count: int):
    return make_state({"Sun": 0.0, "Moon": 0.0}, [make_relationship("Sun", "Moon", angle, 1.0)] * count)

def test_a_calm_easy_sky_is_an_intro():
    assert pick_section(sky(0, 2)) == "intro"

def test_a_calm_tense_sky_is_a_breakdown():
    assert pick_section(sky(180, 2)) == "breakdown"

def test_a_busy_easy_sky_is_a_build():
    assert pick_section(sky(0, 8)) == "build"

def test_a_busy_tense_sky_is_a_peak():
    assert pick_section(sky(90, 8)) == "peak"

def test_an_intro_drops_the_snare_but_keeps_the_kick():
    drums = {"kick": [True, False], "snare": [False, True]}
    assert arrange_drums(drums, SECTIONS["intro"]) == {"kick": [True, False], "snare": [False, False]}

def test_a_breakdown_drops_the_kick():
    drums = {"kick": [True, False], "snare": [False, True]}
    assert arrange_drums(drums, SECTIONS["breakdown"])["kick"] == [False, False]

def test_sparse_sections_drop_the_ghost_roll_but_keep_the_planets():
    planet = BassStep(notes=("A1",))
    bars = [[planet, BassStep(notes=("F1",), ghost=True)]]
    assert arrange_bass(bars, SECTIONS["intro"]) == [[planet, BassStep()]]

def test_full_sections_keep_everything():
    bars = [[BassStep(notes=("F1",), ghost=True)]]
    assert arrange_bass(bars, SECTIONS["peak"]) == bars