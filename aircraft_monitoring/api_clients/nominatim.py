import requests

from aircraft_monitoring.exceptions import APIRequestError


class NominatimClient:
    """Клиент для получения географических данных через Nominatim."""

    BASE_URL = "https://nominatim.openstreetmap.org/search"

    def search_country(self, country: str) -> dict:
        """Получает GeoJSON с границами страны."""

        params = {
            "country": country,
            "format": "geojson",
            "polygon_geojson": 1,
        }

        headers = {
            "User-Agent": "AircraftMonitoring/1.0",
        }

        try:
            response = requests.get(
                self.BASE_URL,
                params=params,
                headers=headers,
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()

        except requests.RequestException as error:
            raise APIRequestError(f"Ошибка запроса к Nominatim: {error}") from error

        if not data.get("features"):
            raise APIRequestError(f"Не удалось получить границы страны: {country}")

        return data
