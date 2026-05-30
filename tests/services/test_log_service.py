from unittest.mock import patch, MagicMock

from app.services.log_service import LogService


class TestLogService:

    @patch("app.services.log_service.LogRepository")
    @patch("app.services.log_service.AppLog")
    def test_info_log(
        self,
        mock_app_log,
        mock_repo
    ):
        log_instance = MagicMock()
        mock_app_log.return_value = log_instance

        LogService.info(
            message="Order created",
            service="OrderService",
            method="POST",
            endpoint="/orders"
        )

        mock_app_log.assert_called_once_with(
            level="INFO",
            service="OrderService",
            method="POST",
            endpoint="/orders",
            message="Order created"
        )

        mock_repo.create.assert_called_once_with(
            log_instance
        )

    @patch("app.services.log_service.LogRepository")
    @patch("app.services.log_service.AppLog")
    def test_error_log(
        self,
        mock_app_log,
        mock_repo
    ):
        log_instance = MagicMock()
        mock_app_log.return_value = log_instance

        LogService.error(
            message="Database error",
            service="OrderService",
            method="GET",
            endpoint="/orders"
        )

        mock_app_log.assert_called_once_with(
            level="ERROR",
            service="OrderService",
            method="GET",
            endpoint="/orders",
            message="Database error"
        )

        mock_repo.create.assert_called_once_with(
            log_instance
        )

    @patch("app.services.log_service.LogRepository")
    def test_get_logs(
        self,
        mock_repo
    ):
        logs = [
            MagicMock(id=1),
            MagicMock(id=2)
        ]

        mock_repo.get_all.return_value = logs

        result = LogService.get_logs()

        assert result == logs

        mock_repo.get_all.assert_called_once()