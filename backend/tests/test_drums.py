from music.drums import DRUM_PATTERNS, drum_hits, hits

def test_every_grid_is_one_bar_of_hits_and_rests():
    for pattern in DRUM_PATTERNS.values():
        for grid in pattern.values():
            assert len(grid) == 16
            assert set(grid) <= {"x", "."}

def test_a_grid_turns_into_hits():
    assert hits("x..x") == [True, False, False, True]

def test_half_time_puts_the_snare_on_beat_three():
    snare = drum_hits("half_time")["snare"]
    assert [step for step, hit in enumerate(snare) if hit] == [8]