import datetime
from astronomy.models import CelestialRequest
from music.groove import OCTAVE_SHAPES, RHYTHMS, TURNAROUNDS, pick_octave_shape, pick_rhythm, pick_turnaround
from tests.test_sequencer import make_state

def test_every_cell_covers_the_three_steps_after_the_kick():
    for cell in [*RHYTHMS.values(), *OCTAVE_SHAPES.values()]:
        assert len(cell) == 3

def test_the_menus_combine_into_48_grooves():
    assert len(RHYTHMS) * len(OCTAVE_SHAPES) * len(TURNAROUNDS) == 48

def test_the_moons_quarter_picks_the_rhythm():
    picks = [pick_rhythm(make_state({"Sun": 0.0, "Moon": moon})) for moon in (10.0, 100.0, 190.0, 280.0)]
    assert picks == ["rolling", "gallop", "skip", "offbeat"]

def test_the_suns_key_slice_cycles_through_the_shapes():
    picks = [pick_octave_shape(make_state({"Sun": sun, "Moon": 0.0})) for sun in (0.0, 30.0, 60.0, 90.0, 120.0)]
    assert picks == ["flat", "bounce", "lift", "peak", "flat"]

def test_the_turnaround_is_the_same_every_time_for_a_date():
    request = CelestialRequest(date=datetime.date(2026, 9, 2))
    assert pick_turnaround(request) == pick_turnaround(request)
    assert pick_turnaround(request) in TURNAROUNDS