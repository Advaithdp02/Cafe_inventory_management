from unittest.mock import patch, MagicMock


class TestInventoryRoutes:

    @patch("app.routes.inventory_routes.InventoryService")
    def test_create_inventory_success(
        self,
        mock_inventory_service,
        client
    ):
        item = MagicMock()

        item.model_dump.return_value = {
            "id": 1,
            "item_name": "Coffee Beans",
            "quantity": 50
        }

        mock_inventory_service.create_item.return_value = item

        response = client.post(
            "/inventory",
            json={
                "item_name": "Coffee Beans",
                "quantity": 50
            }
        )

        assert response.status_code == 201

        data = response.get_json()

        assert data["success"] is True
        assert data["message"] == "Inventory updated"

    @patch("app.routes.inventory_routes.InventoryService")
    def test_get_inventory_success(
        self,
        mock_inventory_service,
        client
    ):
        item1 = MagicMock()
        item1.model_dump.return_value = {
            "id": 1,
            "item_name": "Coffee",
            "quantity": 10
        }

        item2 = MagicMock()
        item2.model_dump.return_value = {
            "id": 2,
            "item_name": "Milk",
            "quantity": 20
        }

        mock_inventory_service.get_items.return_value = [
            item1,
            item2
        ]

        response = client.get("/inventory")

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["count"] == 2
        assert len(data["data"]) == 2

    @patch("app.routes.inventory_routes.InventoryService")
    def test_get_inventory_item_success(
        self,
        mock_inventory_service,
        client
    ):
        item = MagicMock()

        item.model_dump.return_value = {
            "id": 1,
            "item_name": "Coffee",
            "quantity": 10
        }

        mock_inventory_service.get_item.return_value = item

        response = client.get(
            "/inventory/1"
        )

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["data"]["id"] == 1

    @patch("app.routes.inventory_routes.InventoryService")
    def test_update_inventory_success(
        self,
        mock_inventory_service,
        client
    ):
        item = MagicMock()

        item.model_dump.return_value = {
            "id": 1,
            "item_name": "Coffee",
            "quantity": 100
        }

        mock_inventory_service.update_item.return_value = item

        response = client.patch(
            "/inventory/1",
            json={
                "quantity": 100
            }
        )

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["message"] == "Inventory updated"