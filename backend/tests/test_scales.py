from music.mapping import MODES
from music.scales import SCALE_STEPS, note_for_degree

def test_degree_one_is_the_key():
    assert note_for_degree("F", "Mixolydian", 1, 2) == "F2"

def test_octave_ticks_over_at_c():
    assert note_for_degree("F", "Mixolydian", 5, 2) == "C3"

def test_degrees_above_seven_climb_an_octave():
    assert note_for_degree("F", "Mixolydian", 8, 2) == "F3"
    assert note_for_degree("F", "Mixolydian", 12, 2) == "C4"

def test_scale_changes_the_note():
    assert note_for_degree("C", "Ionian", 3, 2) == "E2"
    assert note_for_degree("C", "Aeolian", 3, 2) == "D#2"

def test_every_mode_has_seven_steps():
    for mode in MODES:
        assert len(SCALE_STEPS[mode]) == 7