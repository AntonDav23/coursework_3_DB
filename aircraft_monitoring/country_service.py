import time

from aircraft_monitoring.api_clients.nominatim import NominatimClient
from aircraft_monitoring.countries import COUNTRIES
from aircraft_monitoring.db_manager import DBManager
from aircraft_monitoring.geo import get_country_bounds


class CountryService:
    """Сервис загрузки информации о странах."""

    def __init__(self, db_manager: DBManager):
        self.db_manager = db_manager
        self.nominatim_client = NominatimClient()

    def load_countries(self):
        """Получает границы стран и сохраняет их в базе данных."""

        for code, name in COUNTRIES.items():
            print(f"Получаем границы страны: {name}")

            geojson = self.nominatim_client.search_country(name)

            bounds = get_country_bounds(geojson)

            country_id = self.db_manager.insert_country(
                name=name,
                code=code,
                bounds=bounds,
            )

            print(f"Страна {name} сохранена. ID: {country_id}")

            time.sleep(1)
