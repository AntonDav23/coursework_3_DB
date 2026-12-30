class AircraftMonitoringError(Exception):
    """Базовое исключение приложения."""


class DatabaseConnectionError(AircraftMonitoringError):
    """Ошибка подключения к базе данных."""


class APIRequestError(AircraftMonitoringError):
    """Ошибка при обращении к внешнему API."""


class DataProcessingError(AircraftMonitoringError):
    """Ошибка обработки полученных данных."""
