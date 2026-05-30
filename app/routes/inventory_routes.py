from flask import Blueprint, request, jsonify

from app.services.inventory_service import InventoryService

from app.dtos.inventory_dto import (
    CreateInventoryDTO,
    UpdateInventoryDTO
)

inventory_bp = Blueprint(
    "inventory",
    __name__,
    url_prefix="/inventory"
)
@inventory_bp.post("")
def create_inventory():
    """
    Create Inventory Item
    ---
    tags:
      - Inventory

    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            item_name:
              type: string
              example: Coffee Beans
            quantity:
              type: integer
              example: 50

    responses:
      201:
        description: Inventory item created or updated
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            message:
              type: string
              example: Inventory updated
            data:
              type: object
    """

    dto = CreateInventoryDTO(
        **request.get_json()
    )

    item = InventoryService.create_item(dto)

    return jsonify({
        "success": True,
        "message": "Inventory updated",
        "data": item.model_dump()
    }), 201
@inventory_bp.get("")
def get_inventory():
    """
    Get All Inventory Items
    ---
    tags:
      - Inventory

    responses:
      200:
        description: List of inventory items
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            count:
              type: integer
              example: 5
            data:
              type: array
              items:
                type: object
    """

    items = InventoryService.get_items()

    return jsonify({
        "success": True,
        "count": len(items),
        "data": [
            item.model_dump()
            for item in items
        ]
    })
@inventory_bp.get("/<int:item_id>")
def get_inventory_item(item_id):
    """
    Get Inventory Item By ID
    ---
    tags:
      - Inventory

    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
        description: Inventory Item ID

    responses:
      200:
        description: Inventory item found
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            data:
              type: object

      404:
        description: Inventory item not found
    """

    item = InventoryService.get_item(
        item_id
    )

    return jsonify({
        "success": True,
        "data": item.model_dump()
    })
@inventory_bp.patch("/<int:item_id>")
def update_inventory(item_id):
    """
    Update Inventory Item
    ---
    tags:
      - Inventory

    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
        description: Inventory Item ID

      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            quantity:
              type: integer
              example: 100

    responses:
      200:
        description: Inventory updated successfully
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            message:
              type: string
              example: Inventory updated
            data:
              type: object

      404:
        description: Inventory item not found
    """

    dto = UpdateInventoryDTO(
        **request.get_json()
    )

    item = InventoryService.update_item(
        item_id,
        dto
    )

    return jsonify({
        "success": True,
        "message": "Inventory updated",
        "data": item.model_dump()
    })