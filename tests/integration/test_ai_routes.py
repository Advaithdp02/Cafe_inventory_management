import io
from unittest.mock import patch, MagicMock


class TestAIRoutes:

    @patch("app.routes.ai_routes.AIService")
    def test_upload_inventory_image_success(
        self,
        mock_ai_service,
        client
    ):
        inventory = MagicMock(
            item_name="Coffee Beans",
            quantity=5
        )

        mock_ai_service.process_image.return_value = (
            inventory
        )

        response = client.post(
            "/inventory/upload",
            data={
                "image": (
                    io.BytesIO(b"fake image data"),
                    "coffee.jpg"
                )
            },
            content_type="multipart/form-data"
        )

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["item_name"] == "Coffee Beans"
        assert data["quantity"] == 5

        mock_ai_service.process_image.assert_called_once()

    def test_upload_inventory_image_missing_file(
        self,
        client
    ):
        response = client.post(
            "/inventory/upload",
            data={},
            content_type="multipart/form-data"
        )

        assert response.status_code == 400

        data = response.get_json()

        assert data["success"] is False
        assert data["message"] == "Image is required"