from app.ai.gemini_client import GeminiClient
from app.services.inventory_service import InventoryService
from app.dtos.inventory_dto import CreateInventoryDTO
from app.services.log_service import LogService


class AIService:

    @staticmethod
    def process_image(image_path: str):

        result = GeminiClient.identify_inventory_item(
            image_path
        )

        dto = CreateInventoryDTO(
            item_name=result["item_name"],
            quantity=result["quantity"]
        )
        LogService.info(
        message=f"AI recognized item: {result['item_name']}",
        service="AIService"
        )
        return InventoryService.create_item(dto)