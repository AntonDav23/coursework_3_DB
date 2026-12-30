from dataclasses import dataclass


@dataclass
class Aircraft:
    """Модель воздушного судна."""

    icao24: str
    callsign: str | None
    origin_country: str
    longitude: float | None
    latitude: float | None
    altitude: float | None
    velocity: float | None
    heading: float | None
    vertical_rate: float | None
    on_ground: bool
