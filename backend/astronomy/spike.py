from skyfield.api import Loader

load = Loader("../data/ephemeris")

BODIES = {
    "Sun": "sun",
    "Moon": "moon",
    "Mercury": "mercury",
    "Venus": "venus",
    "Mars": "mars barycenter",
    "Jupiter": "jupiter barycenter",
    "Saturn": "saturn barycenter",
    "Uranus": "uranus barycenter",
    "Neptune": "neptune barycenter",
}


def main() -> None:
    ts = load.timescale()
    eph = load("de440s.bsp")
    earth = eph["earth"]

    t = ts.utc(2026, 9, 2, 12, 0, 0)
    print(f"{t.utc_strftime('%Y-%m-%d %H:%M UTC')}  geocentric ecliptic\n")

    for label, key in BODIES.items():
        astrometric = earth.at(t).observe(eph[key]).apparent()
        lat, lon, distance = astrometric.ecliptic_latlon(epoch=t)
        print(
            f"{label:8} lon={lon.degrees:10.5f}  "
            f"lat={lat.degrees:+9.5f}  dist={distance.au:12.8f} au"
        )


if __name__ == "__main__":
    main()
