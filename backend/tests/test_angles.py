from astronomy.angles import angular_separation, normalize_angle


def test_normalize_angle_wraps_into_0_to_360():
    assert normalize_angle(45) == 45
    assert normalize_angle(370) == 10
    assert normalize_angle(720) == 0
    assert normalize_angle(-10) == 350


def test_angular_separation_takes_the_short_way_round():
    assert angular_separation(100, 10) == 90
    assert angular_separation(359, 1) == 2
    assert angular_separation(1, 359) == 2
    assert angular_separation(0, 180) == 180
    assert angular_separation(10, 10) == 0