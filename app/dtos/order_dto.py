from pydantic import Field
from typing import List

from app.dtos.common_dto import BaseDTO
from app.enums.order_status import OrderStatus

class CreateOrderItemDTO(BaseDTO):
    item_name: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


class CreateOrderDTO(BaseDTO):
    customer_name: str
    items: List[CreateOrderItemDTO]


class UpdateOrderStatusDTO(BaseDTO):
    status: OrderStatus


class OrderItemResponseDTO(BaseDTO):
    id: int
    item_name: str
    quantity: int
    price: float


class OrderResponseDTO(BaseDTO):
    id: int
    customer_name: str
    status: str
    total_amount: float
    items: List[OrderItemResponseDTO] = []