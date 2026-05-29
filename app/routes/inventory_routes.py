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

    item = InventoryService.get_item(
        item_id
    )

    return jsonify({
        "success": True,
        "data": item.model_dump()
    })
@inventory_bp.patch("/<int:item_id>")
def update_inventory(item_id):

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