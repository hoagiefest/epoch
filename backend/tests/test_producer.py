from music.models import BassStep, Groove, MusicalSetting
from music.producer import apply_groove, cap_accents, clear_kick_ghosts, fold_leaps, pitch, shift_octave, steady_register, switch_accents
from music.drums import hits

GHOST = BassStep(notes=("F1",), ghost=True)
PLANET = BassStep(notes=("A1",))
BAR_OF_GHOSTS = [GHOST] * 16
FOUR_ON_THE_FLOOR = hits("x...x...x...x...")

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

def test_pitch_counts_semitones_from_the_bottom():
    assert pitch("C1") == 12
    assert pitch("B1") == 23

def test_pitch_rises_by_one_across_the_octave_number_change():
    assert pitch("C2") - pitch("B1") == 1

def test_pitch_measures_a_leap():
    assert pitch("A2") - pitch("B1") == 10

def test_a_big_leap_up_folds_down_an_octave():
    pattern = [BassStep(notes=("F1",)), BassStep(notes=("D#2",))]
    assert fold_leaps(pattern) == [BassStep(notes=("F1",)), BassStep(notes=("D#1",))]

def test_a_big_leap_down_folds_up_an_octave():
    pattern = [BassStep(notes=("C2",)), BassStep(notes=("D1",))]
    assert fold_leaps(pattern) == [BassStep(notes=("C2",)), BassStep(notes=("D2",))]

def test_fifths_and_octave_jumps_are_kept():
    pattern = [BassStep(notes=("F1",)), BassStep(notes=("C2",)), BassStep(notes=("C3",))]
    assert fold_leaps(pattern) == pattern

def test_ghost_notes_never_fold():
    pattern = [BassStep(notes=("D2",)), BassStep(notes=("F1",), ghost=True)]
    assert fold_leaps(pattern) == pattern

def test_later_notes_follow_a_fold_and_keep_their_accent():
    pattern = [BassStep(notes=("F1",)), BassStep(notes=("D#2",), accent=0.5), BassStep(notes=("C2",))]
    assert fold_leaps(pattern) == [
        BassStep(notes=("F1",)),
        BassStep(notes=("D#1",), accent=0.5),
        BassStep(notes=("C1",)),
    ]

def test_ghosts_on_kick_steps_become_silent():
    pattern = [PLANET, GHOST, GHOST, GHOST, GHOST]
    assert clear_kick_ghosts(pattern, FOUR_ON_THE_FLOOR)[4] == BassStep()

def test_ghosts_between_kicks_keep_rolling():
    pattern = [PLANET, GHOST, GHOST, GHOST, GHOST]
    assert clear_kick_ghosts(pattern, FOUR_ON_THE_FLOOR)[1:4] == [GHOST, GHOST, GHOST]

def test_planet_notes_on_kick_steps_stay():
    pattern = [PLANET, GHOST, GHOST, GHOST, PLANET]
    assert clear_kick_ghosts(pattern, FOUR_ON_THE_FLOOR) == pattern

def test_strong_accents_switch_fully_on():
    pattern = [BassStep(notes=("F1",), accent=0.84, slide=0.3)]
    assert switch_accents(pattern) == [BassStep(notes=("F1",), accent=1.0, slide=0.3)]

def test_weak_accents_switch_off():
    pattern = [BassStep(notes=("F1",), accent=0.43)]
    assert switch_accents(pattern) == [BassStep(notes=("F1",), accent=0.0)]

def test_an_accent_exactly_at_the_threshold_switches_on():
    pattern = [BassStep(notes=("F1",), accent=0.5)]
    assert switch_accents(pattern)[0].accent == 1.0

def accents(*values: float) -> list[BassStep]:
    return [BassStep(notes=("F1",), accent=value) for value in values]

def test_only_the_four_strongest_accents_are_kept():
    capped = cap_accents(accents(0.9, 0.2, 0.8, 0.7, 0.6, 0.95))
    assert [step.accent for step in capped] == [0.9, 0.0, 0.8, 0.7, 0.0, 0.95]

def test_four_or_fewer_accents_are_untouched():
    pattern = accents(0.9, 0.0, 0.3, 0.7)
    assert cap_accents(pattern) == pattern

def test_ties_go_to_the_earlier_step():
    capped = cap_accents(accents(1.0, 1.0, 1.0, 1.0, 1.0))
    assert [step.accent for step in capped] == [1.0, 1.0, 1.0, 1.0, 0.0]

def test_the_rhythm_rests_where_the_cell_rests():
    grooved = apply_groove(BAR_OF_GHOSTS, Groove("gallop", "flat", "none"))
    assert grooved[3] == BassStep()
    assert grooved[2] == GHOST

def test_the_octave_shape_lifts_its_slot():
    grooved = apply_groove(BAR_OF_GHOSTS, Groove("rolling", "bounce", "none"))
    assert grooved[2] == BassStep(notes=("F2",), ghost=True)

def test_planets_and_downbeats_are_left_alone():
    pattern = [GHOST, GHOST, PLANET, GHOST, GHOST]
    grooved = apply_groove(pattern, Groove("offbeat", "peak", "none"))
    assert grooved[2] == PLANET
    assert grooved[4] == GHOST

def test_a_fill_sounds_every_slot_of_the_last_beat():
    grooved = apply_groove(BAR_OF_GHOSTS, Groove("offbeat", "flat", "fill"))
    assert grooved[13:16] == [GHOST, GHOST, GHOST]

def test_a_breath_rests_the_last_beat():
    grooved = apply_groove(BAR_OF_GHOSTS, Groove("rolling", "flat", "breath"))
    assert grooved[13:16] == [BassStep(), BassStep(), BassStep()]

def test_half_time_only_clears_ghosts_under_its_kicks():
    cleared = clear_kick_ghosts(BAR_OF_GHOSTS, hits("x.........x....."))
    assert [step for step, s in enumerate(cleared) if s == BassStep()] == [0, 10]