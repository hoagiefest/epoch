import datetime

from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state

# Reference value from JPL Horizons:
#   target Sun, observer geocentric (500@399), 2026-09-02 12:00 UTC,
#   quantity 31 (observer ecliptic lon. & lat.), ecliptic of date.
JPL_SUN_LONGITUDE = 160.0445427

def test_sun_longitude_matches_jpl_horizons():
    request = CelestialRequest(date=datetime.date(2026, 9, 2))
    state = calculate_celestial_state(request)

    sun = state.bodies[0]
    assert sun.name == "Sun"
    assert abs(sun.longitude - JPL_SUN_LONGITUDE) < 0.001

def test_angular_velocity_spots_retrograde():
    state = calculate_celestial_state(CelestialRequest(date=datetime.date(2026, 9, 2)))
    speeds = {body.name: body.angular_velocity for body in state.bodies}
    assert 0.95 < speeds["Sun"] < 1.02
    assert speeds["Saturn"] < 0
    assert speeds["Neptune"] < 0