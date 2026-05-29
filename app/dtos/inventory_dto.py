from pydantic import BaseModel


class CreateInventoryDTO(BaseModel):
    item_name: str
    quantity: int


class UpdateInventoryDTO(BaseModel):
    quantity: int


class InventoryResponseDTO(BaseModel):
    id: int
    item_name: str
    quantity: int