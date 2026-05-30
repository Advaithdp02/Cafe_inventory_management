from unittest.mock import patch, MagicMock

from app.services.ai_service import AIService


class TestAIService:

    @patch("app.services.ai_service.LogService")
    @patch("app.services.ai_service.InventoryService")
    @patch("app.services.ai_service.CreateInventoryDTO")
    @patch("app.services.ai_service.GeminiClient")
    def test_process_image_success(
        self,
        mock_gemini,
        mock_dto,
        mock_inventory_service,
        mock_log
    ):
        mock_gemini.identify_inventory_item.return_value = {
            "item_name": "Coffee Beans",
            "quantity": 5
        }

        dto_instance = MagicMock()
        mock_dto.return_value = dto_instance

        mock_inventory_service.create_item.return_value = (
            "inventory_response"
        )

        result = AIService.process_image(
            "uploads/coffee.jpg"
        )

        assert result == "inventory_response"

        mock_gemini.identify_inventory_item.assert_called_once_with(
            "uploads/coffee.jpg"
        )

        mock_dto.assert_called_once_with(
            item_name="Coffee Beans",
            quantity=5
        )

        mock_inventory_service.create_item.assert_called_once_with(
            dto_instance
        )

        mock_log.info.assert_called_once()