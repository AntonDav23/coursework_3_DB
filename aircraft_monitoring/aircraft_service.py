from aircraft_monitoring.db_manager import DBManager
from aircraft_monitoring.services import AircraftService


class AircraftDataService:
    """Сервис загрузки воздушных судов для всех стран."""

    def __init__(self, db_manager: DBManager):
        self.db_manager = db_manager
        self.aircraft_service = AircraftService()

    def load_aircraft(self):
        """Получает воздушные суда и сохраняет их в базе данных."""

        countries = self.db_manager.get_all_countries()

        for country in countries:
            country_id = country[0]
            country_name = country[1]

            min_longitude = country[3]
            min_latitude = country[4]
            max_longitude = country[5]
            max_latitude = country[6]

            print(f"Получаем воздушные суда над страной: {country_name}")

            aircraft_list = self.aircraft_service.get_aircraft_by_bounds(
                lamin=min_latitude,
                lomin=min_longitude,
                lamax=max_latitude,
                lomax=max_longitude,
            )

            for aircraft in aircraft_list:
                self.db_manager.insert_aircraft(
                    aircraft=aircraft,
                    country_id=country_id,
                )

            print(f"Страна {country_name}: получено воздушных судов — {len(aircraft_list)}")
