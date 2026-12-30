from aircraft_monitoring.aircraft_service import AircraftDataService
from aircraft_monitoring.country_service import CountryService
from aircraft_monitoring.db_manager import DBManager


def main():
    """Точка входа в приложение."""

    db_manager = DBManager()

    try:
        db_manager.database.connect()
        print("Подключение к PostgreSQL успешно!")

        db_manager.create_tables()
        print("Таблицы созданы или уже существуют.")

        country_service = CountryService(db_manager)
        country_service.load_countries()

        print("Загрузка стран завершена!")

        aircraft_data_service = AircraftDataService(db_manager)
        aircraft_data_service.load_aircraft()

        print("Загрузка воздушных судов завершена!")

    finally:
        db_manager.close()


if __name__ == "__main__":
    main()
