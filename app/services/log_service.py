from app.models.app_log import AppLog
from app.repositories.log_repository import LogRepository


class LogService:

    @staticmethod
    def info(
        message,
        service=None,
        method=None,
        endpoint=None
    ):

        log = AppLog(
            level="INFO",
            service=service,
            method=method,
            endpoint=endpoint,
            message=message
        )

        LogRepository.create(log)

    @staticmethod
    def error(
        message,
        service=None,
        method=None,
        endpoint=None
    ):

        log = AppLog(
            level="ERROR",
            service=service,
            method=method,
            endpoint=endpoint,
            message=message
        )

        LogRepository.create(log)
    @staticmethod
    def get_logs():
        return LogRepository.get_all()