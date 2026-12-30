from aircraft_monitoring.aircraft import Aircraft
from aircraft_monitoring.database import Database


class DBManager:
    """Класс для выполнения операций с базой данных."""

    def __init__(self):
        self.database = Database()

    def create_tables(self):
        """Создаёт таблицы стран и воздушных судов."""

        query = """
        CREATE TABLE IF NOT EXISTS countries (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            code VARCHAR(10) UNIQUE NOT NULL,
            min_longitude FLOAT NOT NULL,
            min_latitude FLOAT NOT NULL,
            max_longitude FLOAT NOT NULL,
            max_latitude FLOAT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS aircraft (
            id SERIAL PRIMARY KEY,
            icao24 VARCHAR(20) UNIQUE NOT NULL,
            callsign VARCHAR(20),
            origin_country VARCHAR(100),
            longitude FLOAT,
            latitude FLOAT,
            altitude FLOAT,
            velocity FLOAT,
            heading FLOAT,
            vertical_rate FLOAT,
            on_ground BOOLEAN,
            country_id INTEGER REFERENCES countries(id)
        );
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)

        connection.commit()

    def insert_country(self, name: str, code: str, bounds: tuple) -> int:
        """Добавляет страну в базу данных и возвращает её ID."""

        query = """
        INSERT INTO countries (
            name,
            code,
            min_longitude,
            min_latitude,
            max_longitude,
            max_latitude
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (code) DO UPDATE SET
            name = EXCLUDED.name,
            min_longitude = EXCLUDED.min_longitude,
            min_latitude = EXCLUDED.min_latitude,
            max_longitude = EXCLUDED.max_longitude,
            max_latitude = EXCLUDED.max_latitude
        RETURNING id;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(
                query,
                (name, code, *bounds),
            )
            country_id = cursor.fetchone()[0]

        connection.commit()

        return country_id

    def insert_aircraft(self, aircraft: Aircraft, country_id: int) -> None:
        """Добавляет или обновляет воздушное судно в базе данных."""

        query = """
        INSERT INTO aircraft (
            icao24,
            callsign,
            origin_country,
            longitude,
            latitude,
            altitude,
            velocity,
            heading,
            vertical_rate,
            on_ground,
            country_id
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (icao24) DO UPDATE SET
            callsign = EXCLUDED.callsign,
            origin_country = EXCLUDED.origin_country,
            longitude = EXCLUDED.longitude,
            latitude = EXCLUDED.latitude,
            altitude = EXCLUDED.altitude,
            velocity = EXCLUDED.velocity,
            heading = EXCLUDED.heading,
            vertical_rate = EXCLUDED.vertical_rate,
            on_ground = EXCLUDED.on_ground,
            country_id = EXCLUDED.country_id;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(
                query,
                (
                    aircraft.icao24,
                    aircraft.callsign,
                    aircraft.origin_country,
                    aircraft.longitude,
                    aircraft.latitude,
                    aircraft.altitude,
                    aircraft.velocity,
                    aircraft.heading,
                    aircraft.vertical_rate,
                    aircraft.on_ground,
                    country_id,
                ),
            )

        connection.commit()

    def get_countries_and_aeroplanes_count(self) -> list[tuple]:
        """Возвращает страны и количество воздушных судов в каждой."""

        query = """
        SELECT
            countries.name,
            COUNT(aircraft.id) AS aircraft_count
        FROM countries
        LEFT JOIN aircraft
            ON countries.id = aircraft.country_id
        GROUP BY countries.id, countries.name
        ORDER BY countries.name;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def get_all_aeroplanes(self) -> list[tuple]:
        """Возвращает все воздушные суда из базы данных."""

        query = """
        SELECT
            icao24,
            callsign,
            origin_country,
            longitude,
            latitude,
            altitude,
            velocity,
            heading,
            vertical_rate,
            on_ground
        FROM aircraft
        ORDER BY icao24;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def get_avg_speed(self) -> float | None:
        """Возвращает среднюю скорость всех воздушных судов."""

        query = """
        SELECT AVG(velocity)
        FROM aircraft
        WHERE velocity IS NOT NULL;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)
            result = cursor.fetchone()

        return float(result[0]) if result[0] is not None else None

    def get_aeroplanes_with_higher_speed(self) -> list[tuple]:
        """Возвращает воздушные суда со скоростью выше средней."""

        query = """
        SELECT
            icao24,
            callsign,
            origin_country,
            velocity
        FROM aircraft
        WHERE velocity > (
            SELECT AVG(velocity)
            FROM aircraft
            WHERE velocity IS NOT NULL
        )
        ORDER BY velocity DESC;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def get_aeroplanes_by_keyword(self, keyword: str) -> list[tuple]:
        """Ищет воздушные суда по ключевому слову в позывном или стране."""

        query = """
        SELECT
            icao24,
            callsign,
            origin_country,
            velocity
        FROM aircraft
        WHERE callsign ILIKE %s
        ORDER BY icao24;
        """

        search_pattern = f"%{keyword}%"

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(
                query,
                (search_pattern,),
            )
            return cursor.fetchall()

    def get_all_countries(self) -> list[tuple]:
        """Возвращает все страны с их географическими границами."""

        query = """
        SELECT
            id,
            name,
            code,
            min_longitude,
            min_latitude,
            max_longitude,
            max_latitude
        FROM countries
        ORDER BY name;
        """

        connection = self.database.connect()

        with connection.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    def close(self):
        """Закрывает соединение с базой данных."""
        self.database.close()
