import json
import pytest
from unittest.mock import patch, MagicMock

from app.services.inventory_service import InventoryService
from app.exceptions.not_found_exception import NotFoundException


class TestInventoryService:

    @patch("app.services.inventory_service.redis_client")
    @patch("app.services.inventory_service.LogService")
    @patch("app.services.inventory_service.InventoryRepository")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    @patch("app.services.inventory_service.Inventory")
    def test_create_item_new(
        self,
        mock_inventory,
        mock_response_dto,
        mock_repo,
        mock_log,
        mock_redis
    ):
        dto = MagicMock(
            item_name="Coffee",
            quantity=10
        )

        mock_repo.get_by_name.return_value = None

        inventory_obj = MagicMock()
        mock_inventory.return_value = inventory_obj

        created_item = MagicMock(
            id=1,
            item_name="Coffee",
            quantity=10
        )

        mock_repo.create.return_value = created_item

        InventoryService.create_item(dto)

        mock_repo.create.assert_called_once()
        mock_log.info.assert_called_once()
        mock_redis.delete.assert_called_once_with(
            "inventory:all"
        )

    @patch("app.services.inventory_service.redis_client")
    @patch("app.services.inventory_service.InventoryRepository")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    def test_create_item_existing(
        self,
        mock_response_dto,
        mock_repo,
        mock_redis
    ):
        dto = MagicMock(
            item_name="Coffee",
            quantity=5
        )

        existing = MagicMock(
            id=1,
            item_name="Coffee",
            quantity=10
        )

        mock_repo.get_by_name.return_value = existing

        InventoryService.create_item(dto)

        assert existing.quantity == 15

        mock_repo.update.assert_called_once()
        mock_redis.delete.assert_called_once_with(
            "inventory:all"
        )

    @patch("app.services.inventory_service.redis_client")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    def test_get_items_cache_hit(
        self,
        mock_response_dto,
        mock_redis
    ):
        cached_items = [
            {
                "id": 1,
                "item_name": "Coffee",
                "quantity": 10
            }
        ]

        mock_redis.get.return_value = json.dumps(
            cached_items
        )

        result = InventoryService.get_items()

        assert len(result) == 1

        mock_redis.get.assert_called_once_with(
            "inventory:all"
        )

    @patch("app.services.inventory_service.redis_client")
    @patch("app.services.inventory_service.InventoryRepository")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    def test_get_items_cache_miss(
        self,
        mock_response_dto,
        mock_repo,
        mock_redis
    ):
        mock_redis.get.return_value = None

        item1 = MagicMock(
            id=1,
            item_name="Coffee",
            quantity=10
        )

        mock_repo.get_all.return_value = [item1]

        dto_instance = MagicMock()
        dto_instance.model_dump.return_value = {
            "id": 1,
            "item_name": "Coffee",
            "quantity": 10
        }

        mock_response_dto.return_value = dto_instance

        result = InventoryService.get_items()

        assert len(result) == 1

        mock_repo.get_all.assert_called_once()
        mock_redis.setex.assert_called_once()

    @patch("app.services.inventory_service.InventoryRepository")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    def test_get_item_success(
        self,
        mock_response_dto,
        mock_repo
    ):
        item = MagicMock(
            id=1,
            item_name="Coffee",
            quantity=10
        )

        mock_repo.get_by_id.return_value = item

        InventoryService.get_item(1)

        mock_repo.get_by_id.assert_called_once_with(1)

    @patch("app.services.inventory_service.InventoryRepository")
    def test_get_item_not_found(
        self,
        mock_repo
    ):
        mock_repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            InventoryService.get_item(999)

    @patch("app.services.inventory_service.redis_client")
    @patch("app.services.inventory_service.LogService")
    @patch("app.services.inventory_service.InventoryRepository")
    @patch("app.services.inventory_service.InventoryResponseDTO")
    def test_update_item_success(
        self,
        mock_response_dto,
        mock_repo,
        mock_log,
        mock_redis
    ):
        item = MagicMock(
            id=1,
            item_name="Coffee",
            quantity=10
        )

        dto = MagicMock(quantity=20)

        mock_repo.get_by_id.return_value = item

        InventoryService.update_item(
            1,
            dto
        )

        assert item.quantity == 20

        mock_repo.update.assert_called_once()
        mock_log.info.assert_called_once()
        mock_redis.delete.assert_called_once_with(
            "inventory:all"
        )

    @patch("app.services.inventory_service.InventoryRepository")
    def test_update_item_not_found(
        self,
        mock_repo
    ):
        dto = MagicMock(quantity=20)

        mock_repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            InventoryService.update_item(
                999,
                dto
            )