from music.groove import OCTAVE_SHAPES, RHYTHMS, TURNAROUNDS

def test_every_cell_covers_the_three_steps_after_the_kick():
    for cell in [*RHYTHMS.values(), *OCTAVE_SHAPES.values()]:
        assert len(cell) == 3

def test_the_menus_combine_into_48_grooves():
    assert len(RHYTHMS) * len(OCTAVE_SHAPES) * len(TURNAROUNDS) == 48