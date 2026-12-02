import pytest
from astronomy.angles import angular_separation, normalize_angle, relationship_strength, signed_difference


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

def test_relationship_strength_is_full_on_the_exact_angle():
    assert relationship_strength(90, 90) == 1.0

def test_relationship_strength_eases_to_zero_at_and_beyond_the_edge():
    assert relationship_strength(98, 90) == 0.0
    assert relationship_strength(120, 90) == 0.0

def test_relationship_strength_is_half_at_mid_zone_on_both_sides():
    assert relationship_strength(94, 90) == pytest.approx(0.5)
    assert relationship_strength(86, 90) == pytest.approx(0.5)

def test_relationship_strength_follows_a_smooth_curve_not_a_straight_line():
    assert relationship_strength(92, 90) > 0.75

def test_signed_difference_keeps_direction():
    assert signed_difference(12, 10) == 2
    assert signed_difference(10, 12) == -2

def test_signed_difference_crosses_the_seam_the_short_way():
    assert signed_difference(1, 359) == 2
    assert signed_difference(359, 1) == -2

def test_signed_difference_gives_plus_180_for_opposite_points():
    assert signed_difference(0, 180) == 180
    assert signed_difference(180, 0) == 180