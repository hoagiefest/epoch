from music.scales import SCALE_STEPS
from music.styles import DEFAULT_STYLE, STYLES
from music.drums import DRUM_PATTERNS

def test_every_style_uses_known_scales():
    for style in STYLES.values():
        for mode in style.modes:
            assert mode in SCALE_STEPS

def test_every_tempo_range_runs_slow_to_fast():
    for style in STYLES.values():
        assert style.tempo_slowest <= style.tempo_fastest

def test_the_default_style_is_hard_techno():
    assert STYLES[DEFAULT_STYLE].name == "Hard techno"

def test_every_duck_level_is_between_full_dip_and_none():
    for style in STYLES.values():
        assert 0.0 <= style.duck_level <= 1.0

def test_every_style_uses_a_known_drum_pattern():
    for style in STYLES.values():
        assert style.drums in DRUM_PATTERNS