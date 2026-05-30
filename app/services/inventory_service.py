import json
from app.models.inventory import Inventory
from app.repositories.inventory_repository import InventoryRepository
from app.extensions import redis_client

from app.dtos.inventory_dto import (
    CreateInventoryDTO,
    UpdateInventoryDTO,
    InventoryResponseDTO
)
from app.exceptions.not_found_exception import NotFoundException
from app.services.log_service import LogService


class InventoryService:

    @staticmethod
    def create_item(dto: CreateInventoryDTO):

        existing = InventoryRepository.get_by_name(
            dto.item_name
        )

        if existing:
            existing.quantity += dto.quantity
            InventoryRepository.update()
            redis_client.delete("inventory:all")
            return InventoryResponseDTO(
                id=existing.id,
                item_name=existing.item_name,
                quantity=existing.quantity
            )

        item = Inventory(
            item_name=dto.item_name,
            quantity=dto.quantity
        )

        item = InventoryRepository.create(item)
        LogService.info(
        message=f"Inventory item {item.item_name} added",
        service="InventoryService"
        )
        redis_client.delete("inventory:all")

        return InventoryResponseDTO(
            id=item.id,
            item_name=item.item_name,
            quantity=item.quantity
        )

    @staticmethod
    def get_items():

        cached = redis_client.get("inventory:all")

        if cached:
            return [
                InventoryResponseDTO(**item)
                for item in json.loads(cached)
            ]

        items = InventoryRepository.get_all()

        result = [
            InventoryResponseDTO(
                id=item.id,
                item_name=item.item_name,
                quantity=item.quantity
            ).model_dump()
            for item in items
        ]

        redis_client.setex(
            "inventory:all",
            300,
            json.dumps(result)
        )

        return [
            InventoryResponseDTO(**item)
            for item in result
        ]
    @staticmethod
    def get_item(item_id):

        item = InventoryRepository.get_by_id(
            item_id
        )

        if not item:
            raise NotFoundException(
                "Inventory item not found"
            )
        

        return InventoryResponseDTO(
            id=item.id,
            item_name=item.item_name,
            quantity=item.quantity
        )

    @staticmethod
    def update_item(item_id, dto):

        item = InventoryRepository.get_by_id(
            item_id
        )

        if not item:
            raise NotFoundException(
                "Inventory item not found"
            )

        item.quantity = dto.quantity

        InventoryRepository.update()


        LogService.info(
        message=f"Inventory item {item.item_name} updated",
        service="InventoryService"
        )
        redis_client.delete("inventory:all")
        return InventoryResponseDTO(
            id=item.id,
            item_name=item.item_name,
            quantity=item.quantity
        )