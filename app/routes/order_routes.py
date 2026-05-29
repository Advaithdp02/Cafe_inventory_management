from flask import Blueprint, request, jsonify

from app.dtos.order_dto import (
    CreateOrderDTO,
    UpdateOrderStatusDTO
)

from app.services.order_service import OrderService

order_bp = Blueprint(
    "orders",
    __name__,
    url_prefix="/orders"
)
@order_bp.route("", methods=["POST"])
def create_order():

    dto = CreateOrderDTO(**request.json)

    order = OrderService.create_order(dto)

    return jsonify(
        order.model_dump()
    ), 201
@order_bp.route("", methods=["GET"])
def get_orders():

    orders = OrderService.get_orders()

    return jsonify([
        order.model_dump()
        for order in orders
    ])
@order_bp.route("/<int:order_id>/status", methods=["PATCH"])
def update_status(order_id):

    dto = UpdateOrderStatusDTO(
        **request.json
    )

    order = OrderService.update_status(
        order_id,
        dto.status
    )

    return jsonify(
        order.model_dump()
    )