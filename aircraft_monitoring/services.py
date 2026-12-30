from aircraft_monitoring.aircraft import Aircraft
from aircraft_monitoring.api_clients.opensky import OpenSkyClient


class AircraftService:
    """Сервис обработки данных о воздушных судах."""

    def __init__(self):
        self.opensky_client = OpenSkyClient()

    def get_aircraft_by_bounds(
        self,
        lamin: float,
        lomin: float,
        lamax: float,
        lomax: float,
    ) -> list[Aircraft]:
        """Получает данные и преобразует их в объекты Aircraft."""

        states = self.opensky_client.get_aircraft_states(
            lamin=lamin,
            lomin=lomin,
            lamax=lamax,
            lomax=lomax,
        )

        aircraft_list = []

        for state in states:
            aircraft = Aircraft(
                icao24=state[0],
                callsign=state[1].strip() if state[1] else None,
                origin_country=state[2],
                longitude=state[5],
                latitude=state[6],
                altitude=state[7],
                velocity=state[9],
                heading=state[10],
                vertical_rate=state[11],
                on_ground=state[8],
            )

            aircraft_list.append(aircraft)

        return aircraft_list
