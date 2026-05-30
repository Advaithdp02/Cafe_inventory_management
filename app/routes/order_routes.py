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
    """
    Create Order
    ---
    tags:
      - Orders

    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            customer_name:
              type: string
              example: John Doe

            items:
              type: array
              items:
                type: object
                properties:
                  item_name:
                    type: string
                    example: Latte

                  quantity:
                    type: integer
                    example: 2

                  price:
                    type: number
                    example: 120

    responses:
      201:
        description: Order created successfully
        schema:
          type: object

      400:
        description: Validation failed
    """

    dto = CreateOrderDTO(**request.json)

    order = OrderService.create_order(dto)

    return jsonify(
        order.model_dump()
    ), 201
@order_bp.route("", methods=["GET"])
def get_orders():
    """
    Get All Orders
    ---
    tags:
      - Orders

    responses:
      200:
        description: List of orders
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1

              customer_name:
                type: string
                example: John Doe

              status:
                type: string
                example: pending

              total_amount:
                type: number
                example: 240

              items:
                type: array
                items:
                  type: object
    """

    orders = OrderService.get_orders()

    return jsonify([
        order.model_dump()
        for order in orders
    ])
@order_bp.route("/<int:order_id>/status", methods=["PATCH"])
def update_status(order_id):
    """
    Update Order Status
    ---
    tags:
      - Orders

    parameters:
      - name: order_id
        in: path
        type: integer
        required: true
        description: Order ID

      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            status:
              type: string
              enum:
                - pending
                - preparing
                - done
              example: preparing

    responses:
      200:
        description: Order status updated successfully
        schema:
          type: object

      404:
        description: Order not found
    """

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