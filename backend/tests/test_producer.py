from music.producer import shift_octave

def test_shift_octave_moves_a_note_up():
    assert shift_octave("F1", 1) == "F2"

def test_shift_octave_keeps_sharps_and_moves_down():
    assert shift_octave("C#2", -1) == "C#1"

def test_shift_octave_by_zero_changes_nothing():
    assert shift_octave("A#1", 0) == "A#1"