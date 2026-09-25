from dataclasses import dataclass, field
import datetime


@dataclass(frozen=True)
class CelestialBodyState:
    name: str
    longitude: float
    latitude: float
    distance: float
    angular_velocity: float | None = None


@dataclass(frozen=True)
class CelestialRequest:
    date: datetime.date
    time: datetime.time | None = None
    latitude: float | None = None
    longitude: float | None = None
    mode: str = "cosmic"


@dataclass(frozen=True)
class CelestialRelationship:
    body_a: str
    body_b: str
    separation: float
    strengths: dict[int, float] = field(default_factory=dict)


@dataclass(frozen=True)
class CelestialState:
    timestamp: datetime.datetime
    reference_frame: str
    ephemeris_version: str
    bodies: list[CelestialBodyState]
    relationships: list[CelestialRelationship] = field(default_factory=list)
