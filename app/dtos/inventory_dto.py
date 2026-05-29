from pydantic import BaseModel


class InventoryResponseDTO(BaseModel):
    id: int
    item_name: str
    quantity: int