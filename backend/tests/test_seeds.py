import datetime
from astronomy.models import CelestialRequest
from music.seeds import make_seed, make_rng

TEST_DAY = CelestialRequest(date=datetime.date(2026, 9, 2))

def test_make_seed_is_fixed_forever():
    assert make_seed(TEST_DAY, "drums") == 1408711271622672338

def test_make_seed_treats_no_time_as_noon():
    noon = CelestialRequest(date=datetime.date(2026, 9, 2), time=datetime.time(12, 0))
    assert make_seed(TEST_DAY, "drums") == make_seed(noon, "drums")

def test_make_seed_changes_with_each_ingredient():
    base = make_seed(TEST_DAY, "drums")
    next_day = CelestialRequest(date=datetime.date(2026, 9, 3))
    assert make_seed(next_day, "drums") != base
    assert make_seed(TEST_DAY, "bass") != base
    assert make_seed(TEST_DAY, "drums", variation=1) != base

def test_make_rng_rolls_the_same_dice_for_the_same_moment():
    first = make_rng(TEST_DAY, "drums")
    second = make_rng(TEST_DAY, "drums")
    assert [first.random() for _ in range(5)] == [second.random() for _ in range(5)]

def test_make_rng_gives_a_variation_different_dice():
    original = make_rng(TEST_DAY, "drums")
    alternate = make_rng(TEST_DAY, "drums", variation=1)
    assert original.random() != alternate.random()
