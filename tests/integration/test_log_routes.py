from unittest.mock import patch, MagicMock


class TestLogRoutes:

    @patch("app.routes.log_routes.LogService")
    def test_get_logs_success(
        self,
        mock_log_service,
        client
    ):
        log1 = MagicMock(
            id=1,
            level="INFO",
            method="POST",
            endpoint="/inventory",
            message="Inventory item created",
            created_at="2026-05-30T10:00:00",
            service="InventoryService"
        )

        log2 = MagicMock(
            id=2,
            level="ERROR",
            method="GET",
            endpoint="/orders",
            message="Order not found",
            created_at="2026-05-30T10:05:00",
            service="OrderService"
        )

        mock_log_service.get_logs.return_value = [
            log1,
            log2
        ]

        response = client.get("/logs")

        assert response.status_code == 200

        data = response.get_json()

        assert len(data) == 2

        assert data[0]["id"] == 1
        assert data[0]["level"] == "INFO"

        assert data[1]["id"] == 2
        assert data[1]["level"] == "ERROR"

        mock_log_service.get_logs.assert_called_once()