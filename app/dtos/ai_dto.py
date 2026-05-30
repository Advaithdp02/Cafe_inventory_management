from pydantic import BaseModel

class InventoryRecognitionResponseDTO(BaseModel):
    item_name: str
    quantity: int