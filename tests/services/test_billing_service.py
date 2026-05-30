import pytest
from unittest.mock import patch, MagicMock

from app.services.billing_service import BillingService
from app.exceptions.not_found_exception import NotFoundException
from app.exceptions.bad_request_exception import BadRequestException


class TestBillingService:

    @patch("app.services.billing_service.LogService")
    @patch("app.services.billing_service.InvoiceRepository")
    @patch("app.services.billing_service.OrderRepository")
    @patch("app.services.billing_service.InvoiceResponseDTO")
    @patch("app.services.billing_service.Invoice")
    def test_generate_invoice_fixed_discount(
        self,
        mock_invoice_model,
        mock_response_dto,
        mock_order_repo,
        mock_invoice_repo,
        mock_log,
    ):
        order = MagicMock(
            id=1,
            total_amount=100
        )

        mock_order_repo.get_by_id.return_value = order
        mock_invoice_repo.get_by_order_id.return_value = None

        dto = MagicMock(
            tax_percentage=10,
            discount_value=20
        )

        dto.discount_type.value = "fixed"

        created_invoice = MagicMock(
            id=1,
            order_id=1,
            subtotal=100,
            tax_percentage=10,
            discount_type="fixed",
            discount_value=20,
            final_amount=90
        )

        mock_invoice_repo.create.return_value = created_invoice

        BillingService.generate_invoice(1, dto)

        mock_invoice_repo.create.assert_called_once()
        mock_log.info.assert_called_once()

    @patch("app.services.billing_service.LogService")
    @patch("app.services.billing_service.InvoiceRepository")
    @patch("app.services.billing_service.OrderRepository")
    @patch("app.services.billing_service.InvoiceResponseDTO")
    @patch("app.services.billing_service.Invoice")
    def test_generate_invoice_percentage_discount(
        self,
        mock_invoice_model,
        mock_response_dto,
        mock_order_repo,
        mock_invoice_repo,
        mock_log,
    ):
        order = MagicMock(
            id=1,
            total_amount=100
        )

        mock_order_repo.get_by_id.return_value = order
        mock_invoice_repo.get_by_order_id.return_value = None

        dto = MagicMock(
            tax_percentage=10,
            discount_value=10
        )

        dto.discount_type.value = "percentage"

        created_invoice = MagicMock(
            id=1,
            order_id=1,
            subtotal=100,
            tax_percentage=10,
            discount_type="percentage",
            discount_value=10,
            final_amount=99
        )

        mock_invoice_repo.create.return_value = created_invoice

        BillingService.generate_invoice(1, dto)

        mock_invoice_repo.create.assert_called_once()
        mock_log.info.assert_called_once()

    @patch("app.services.billing_service.OrderRepository")
    def test_generate_invoice_order_not_found(
        self,
        mock_order_repo
    ):
        mock_order_repo.get_by_id.return_value = None

        dto = MagicMock()

        with pytest.raises(NotFoundException):
            BillingService.generate_invoice(
                999,
                dto
            )

    @patch("app.services.billing_service.InvoiceRepository")
    @patch("app.services.billing_service.OrderRepository")
    def test_generate_invoice_already_exists(
        self,
        mock_order_repo,
        mock_invoice_repo
    ):
        mock_order_repo.get_by_id.return_value = MagicMock()

        mock_invoice_repo.get_by_order_id.return_value = (
            MagicMock()
        )

        dto = MagicMock()

        with pytest.raises(BadRequestException):
            BillingService.generate_invoice(
                1,
                dto
            )

    @patch("app.services.billing_service.InvoiceRepository")
    @patch("app.services.billing_service.InvoiceResponseDTO")
    def test_get_invoice_success(
        self,
        mock_response_dto,
        mock_repo
    ):
        invoice = MagicMock(
            id=1,
            order_id=1,
            subtotal=100,
            tax_percentage=10,
            discount_type="fixed",
            discount_value=10,
            final_amount=100
        )

        mock_repo.get_by_id.return_value = invoice

        BillingService.get_invoice(1)

        mock_repo.get_by_id.assert_called_once_with(1)

    @patch("app.services.billing_service.InvoiceRepository")
    def test_get_invoice_not_found(
        self,
        mock_repo
    ):
        mock_repo.get_by_id.return_value = None

        with pytest.raises(NotFoundException):
            BillingService.get_invoice(999)

    @patch("app.services.billing_service.InvoiceRepository")
    @patch("app.services.billing_service.InvoiceResponseDTO")
    def test_get_invoices_success(
        self,
        mock_response_dto,
        mock_repo
    ):
        invoice1 = MagicMock(
            id=1,
            order_id=1,
            subtotal=100,
            tax_percentage=10,
            discount_type="fixed",
            discount_value=10,
            final_amount=100
        )

        invoice2 = MagicMock(
            id=2,
            order_id=2,
            subtotal=200,
            tax_percentage=10,
            discount_type="percentage",
            discount_value=5,
            final_amount=209
        )

        mock_repo.get_all.return_value = [
            invoice1,
            invoice2
        ]

        result = BillingService.get_invoices()

        assert len(result) == 2

        mock_repo.get_all.assert_called_once()