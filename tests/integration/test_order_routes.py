import json
import pytest
from unittest.mock import patch, MagicMock

from app.services.order_service import OrderService
from app.enums.order_status import OrderStatus
from app.exceptions.not_found_exception import NotFoundException


class TestOrderService:

    @patch("app.services.order_service.redis_client")
    @patch("app.services.order_service.LogService")
    @patch("app.services.order_service.OrderRepository")
    @patch("app.services.order_service.OrderResponseDTO")
    @patch("app.services.order_service.Order")
    @patch("app.services.order_service.OrderItem")
    def test_create_order_success(
        self,
        mock_order_item,
        mock_order,
        mock_response_dto,
        mock_repo,
        mock_log,
        mock_redis
    ):
        item1 = MagicMock(
            item_name="Coffee",
            quantity=2,
            price=50
        )

        item2 = MagicMock(
            item_name="Tea",
            quantity=1,
            price=30
        )

        dto = MagicMock(
            customer_name="John",
            items=[item1, item2]
        )

        order = MagicMock()
        order.items = []

        mock_order.return_value = order

        saved_order = MagicMock(id=1)

        mock_repo.create.return_value = saved_order
        mock_response_dto.model_validate.return_value = (
            "order_response"
        )

        result = OrderService.create_order(dto)

        assert result == "order_response"

        mock_repo.create.assert_called_once()
        mock_redis.delete.assert_called_once_with(
            "orders:all"
        )
        mock_log.info.assert_called_once()

    @patch("app.services.order_service.OrderRepository")
    @patch("app.services.order_service.OrderResponseDTO")
    def test_get_order_success(
        self,
        mock_response_dto,
        mock_repo
    ):
        order = MagicMock()

        mock_repo.get_by_id.return_value = order

        mock_response_dto.model_validate.return_value = (
            "order_response"
        )

        result = OrderService.get_order(1)

        assert result == "order_response"

        mock_repo.get_by_id.assert_called_once_with(1)

    @patch("app.services.order_service.OrderRepository")
    def test_get_order_not_found(
        self,
        mock_repo
    ):
        mock_repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            OrderService.get_order(999)

    @patch("app.services.order_service.redis_client")
    @patch("app.services.order_service.LogService")
    @patch("app.services.order_service.OrderResponseDTO")
    def test_get_orders_cache_hit(
        self,
        mock_response_dto,
        mock_log,
        mock_redis
    ):
        cached_orders = [
            {
                "id": 1,
                "customer_name": "John",
                "total_amount": 100,
                "status": "pending",
                "items": []
            }
        ]

        mock_redis.get.return_value = json.dumps(
            cached_orders
        )

        result = OrderService.get_orders()

        assert len(result) == 1

        mock_redis.get.assert_called_once_with(
            "orders:all"
        )

        mock_log.info.assert_called_once()

    @patch("app.services.order_service.OrderRepository")
    @patch("app.services.order_service.redis_client")
    @patch("app.services.order_service.OrderResponseDTO")
    def test_get_orders_cache_miss(
        self,
        mock_response_dto,
        mock_redis,
        mock_repo
    ):
        mock_redis.get.return_value = None

        order1 = MagicMock()
        order2 = MagicMock()

        mock_repo.get_all.return_value = [
            order1,
            order2
        ]

        mock_response_dto.model_validate.side_effect = [
            "order1",
            "order2"
        ]

        result = OrderService.get_orders()

        assert result == [
            "order1",
            "order2"
        ]

        mock_repo.get_all.assert_called_once()

    @patch("app.services.order_service.redis_client")
    @patch("app.services.order_service.LogService")
    @patch("app.services.order_service.OrderRepository")
    @patch("app.services.order_service.OrderResponseDTO")
    def test_update_status_success(
        self,
        mock_response_dto,
        mock_repo,
        mock_log,
        mock_redis
    ):
        order = MagicMock(
            id=1,
            status="pending"
        )

        mock_repo.get_by_id.return_value = order

        mock_response_dto.model_validate.return_value = (
            "updated_order"
        )

        result = OrderService.update_status(
            1,
            OrderStatus.DONE
        )

        assert result == "updated_order"
        assert order.status == "done"

        mock_repo.update.assert_called_once()

        mock_redis.delete.assert_called_once_with(
            "orders:all"
        )

        mock_log.info.assert_called_once()

    @patch("app.services.order_service.OrderRepository")
    def test_update_status_not_found(
        self,
        mock_repo
    ):
        mock_repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            OrderService.update_status(
                999,
                OrderStatus.DONE
            )