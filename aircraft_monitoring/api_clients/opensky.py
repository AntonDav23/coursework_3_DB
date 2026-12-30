import requests

from aircraft_monitoring.exceptions import APIRequestError


class OpenSkyClient:
    """Клиент для получения данных о воздушных судах через OpenSky."""

    BASE_URL = "https://opensky-network.org/api/states/all"

    def get_aircraft_states(
        self,
        lamin: float,
        lomin: float,
        lamax: float,
        lomax: float,
    ) -> list:
        """Получает воздушные суда в заданных географических границах."""

        params = {
            "lamin": lamin,
            "lomin": lomin,
            "lamax": lamax,
            "lomax": lomax,
        }

        try:
            response = requests.get(
                self.BASE_URL,
                params=params,
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()

        except requests.RequestException as error:
            raise APIRequestError(f"Ошибка запроса к OpenSky: {error}") from error

        states = data.get("states") or []

        return states
