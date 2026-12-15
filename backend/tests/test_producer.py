from music.models import BassStep, MusicalSetting
from music.producer import shift_octave, steady_register

def test_shift_octave_moves_a_note_up():
    assert shift_octave("F1", 1) == "F2"

def test_shift_octave_keeps_sharps_and_moves_down():
    assert shift_octave("C#2", -1) == "C#1"

def test_shift_octave_by_zero_changes_nothing():
    assert shift_octave("A#1", 0) == "A#1"

def test_low_keys_move_up_an_octave_and_keep_everything_else():
    setting = MusicalSetting(key="C", scale="Aeolian", tempo=140.0)
    pattern = [BassStep(notes=("C1",), ghost=True), BassStep(notes=("D#1", "G1"), accent=0.5)]
    assert steady_register(pattern, setting) == [
        BassStep(notes=("C2",), ghost=True),
        BassStep(notes=("D#2", "G2"), accent=0.5),
    ]

def test_the_lowest_allowed_key_stays_put():
    setting = MusicalSetting(key="E", scale="Phrygian", tempo=140.0)
    pattern = [BassStep(notes=("E1",))]
    assert steady_register(pattern, setting) == [BassStep(notes=("E1",))]

def test_the_highest_low_key_moves_up():
    setting = MusicalSetting(key="D#", scale="Dorian", tempo=140.0)
    pattern = [BassStep(notes=("D#1",))]
    assert steady_register(pattern, setting) == [BassStep(notes=("D#2",))]
    