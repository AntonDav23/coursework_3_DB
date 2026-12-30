from typing import Any


def get_country_bounds(geojson: dict[str, Any]) -> tuple[float, float, float, float]:
    """Извлекает географические границы страны из GeoJSON."""

    coordinates = geojson["features"][0]["geometry"]["coordinates"]

    longitudes = []
    latitudes = []

    def collect_coordinates(data):
        if isinstance(data[0], (int, float)):
            longitudes.append(data[0])
            latitudes.append(data[1])
        else:
            for item in data:
                collect_coordinates(item)

    collect_coordinates(coordinates)

    return (
        min(longitudes),
        min(latitudes),
        max(longitudes),
        max(latitudes),
    )
