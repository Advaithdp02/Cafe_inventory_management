from app.models.order import Order
from app.models.order_item import OrderItem

from app.repositories.order_repository import OrderRepository
from app.enums.order_status import OrderStatus
from app.dtos.order_dto import (
    CreateOrderDTO,
    OrderResponseDTO
)
from app.exceptions.not_found_exception import NotFoundException
from app.services.log_service import LogService

import json
from app.extensions.redis_client import redis_client

class OrderService:
    
    @staticmethod
    def create_order(dto: CreateOrderDTO):

        total_amount = sum(
            item.quantity * item.price
            for item in dto.items
        )

        order = Order(
            customer_name=dto.customer_name,
            total_amount=total_amount
        )

        for item in dto.items:
            order.items.append(
                OrderItem(
                    item_name=item.item_name,
                    quantity=item.quantity,
                    price=item.price
                )
            )

        saved_order = OrderRepository.create(order)
        redis_client.delete("orders:all")
        LogService.info(
        message=f"Order {saved_order.id} created",
        service="OrderService"
        )
        return OrderResponseDTO.model_validate(
            saved_order
        )
    

    @staticmethod
    def get_order(order_id: int):

        order = OrderRepository.get_by_id(order_id)

        if not order:
            raise NotFoundException("Order not found")

        return OrderResponseDTO.model_validate(order)

    @staticmethod
    def get_orders():
        cached = redis_client.get("orders:all")

        if cached:
            LogService.info(
                message="Orders cache hit",
                service="OrderService"
            )

            return [
                OrderResponseDTO(**order)
                for order in json.loads(cached)
            ]


        orders = OrderRepository.get_all()

        return [
            OrderResponseDTO.model_validate(order)
            for order in orders
        ]

    @staticmethod
    def update_status(order_id: int, status: OrderStatus):

        order = OrderRepository.get_by_id(order_id)

        if not order:
            raise NotFoundException("Order not found")

        order.status = status.value

        OrderRepository.update()
        LogService.info(
        message=f"Order {order.id} status updated to {status.value}",
        service="OrderService"
        )
        redis_client.delete("orders:all")


        return OrderResponseDTO.model_validate(order)