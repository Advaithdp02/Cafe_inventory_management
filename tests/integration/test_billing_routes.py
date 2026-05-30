from unittest.mock import patch, MagicMock


class TestBillingRoutes:

    @patch("app.routes.billing_routes.BillingService")
    def test_generate_invoice_success(
        self,
        mock_billing_service,
        client
    ):
        invoice = MagicMock()

        invoice.model_dump.return_value = {
            "id": 1,
            "order_id": 1,
            "subtotal": 100,
            "tax_percentage": 18,
            "discount_type": "percentage",
            "discount_value": 10,
            "final_amount": 106.2
        }

        mock_billing_service.generate_invoice.return_value = (
            invoice
        )

        response = client.post(
            "/billing/generate/1",
            json={
                "tax_percentage": 18,
                "discount_type": "percentage",
                "discount_value": 10
            }
        )

        assert response.status_code == 201

        data = response.get_json()

        assert data["success"] is True
        assert data["message"] == "Invoice generated"

    @patch("app.routes.billing_routes.BillingService")
    def test_get_invoice_success(
        self,
        mock_billing_service,
        client
    ):
        invoice = MagicMock()

        invoice.model_dump.return_value = {
            "id": 1,
            "order_id": 1,
            "subtotal": 100,
            "tax_percentage": 18,
            "discount_type": "percentage",
            "discount_value": 10,
            "final_amount": 106.2
        }

        mock_billing_service.get_invoice.return_value = (
            invoice
        )

        response = client.get(
            "/billing/1"
        )

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["data"]["id"] == 1

    @patch("app.routes.billing_routes.BillingService")
    def test_get_invoices_success(
        self,
        mock_billing_service,
        client
    ):
        invoice1 = MagicMock()
        invoice1.model_dump.return_value = {
            "id": 1
        }

        invoice2 = MagicMock()
        invoice2.model_dump.return_value = {
            "id": 2
        }

        mock_billing_service.get_invoices.return_value = [
            invoice1,
            invoice2
        ]

        response = client.get(
            "/billing"
        )

        assert response.status_code == 200

        data = response.get_json()

        assert data["success"] is True
        assert data["count"] == 2
        assert len(data["data"]) == 2