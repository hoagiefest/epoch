from music.sequencer import step_for_longitude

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