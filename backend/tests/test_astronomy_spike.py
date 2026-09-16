from astronomy.spike import load

# Reference value from JPL Horizons:
#   target Sun, observer geocentric (500@399), 2026-09-02 12:00 UTC,
#   quantity 31 (observer ecliptic lon. & lat.), ecliptic of date.
JPL_SUN_LONGITUDE = 160.0445427


def test_sun_longitude_matches_jpl_horizons():
    ts = load.timescale()
    eph = load("de440s.bsp")
    t = ts.utc(2026, 9, 2, 12, 0, 0)

    astrometric = eph["earth"].at(t).observe(eph["sun"]).apparent()
    _, lon, _ = astrometric.ecliptic_latlon(epoch=t)

    assert abs(lon.degrees - JPL_SUN_LONGITUDE) < 0.001
