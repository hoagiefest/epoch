import datetime

from astronomy.models import CelestialRequest
from astronomy.service import calculate_celestial_state

def main() -> None:
    request = CelestialRequest(date=datetime.date(2026, 9, 2))
    state = calculate_celestial_state(request)

    print(f"{state.timestamp:%Y-%m-%d %H:%M UTC}  {state.reference_frame}\n")
    
    for body in state.bodies:
        print(
            f"{body.name:8} lon={body.longitude:10.5f}  "
            f"lat={body.latitude:+9.5f}  dist={body.distance:12.8f} au"
        )

if __name__ == "__main__":
    main()
