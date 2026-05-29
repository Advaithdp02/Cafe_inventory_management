from app.models.invoice import Invoice
from app.repositories.order_repository import OrderRepository
from app.repositories.invoice_repository import InvoiceRepository
from app.dtos.invoice_dto import InvoiceResponseDTO
from app.exceptions.not_found_exception import NotFoundException
from app.exceptions.bad_request_exception import BadRequestException
from app.services.log_service import LogService
    

class BillingService:

    @staticmethod
    def generate_invoice(order_id, dto):

        order = OrderRepository.get_by_id(order_id)

        if not order:
            raise NotFoundException("Order not found")

        existing = InvoiceRepository.get_by_order_id(order_id)

        if existing:
            raise BadRequestException(
                "Invoice already generated for this order"
            )

        subtotal = float(order.total_amount)

        tax_amount = subtotal * (
            dto.tax_percentage / 100
        )

        amount_after_tax = subtotal + tax_amount

        discount_amount = 0

        if dto.discount_type.value == "fixed":
            discount_amount = dto.discount_value

        elif dto.discount_type.value == "percentage":
            discount_amount = (
                amount_after_tax *
                dto.discount_value / 100
            )

        final_amount = amount_after_tax - discount_amount

        invoice = Invoice(
            order_id=order.id,
            subtotal=subtotal,
            tax_percentage=dto.tax_percentage,
            discount_type=dto.discount_type.value,
            discount_value=dto.discount_value,
            final_amount=final_amount
        )

        invoice = InvoiceRepository.create(invoice)
        LogService.info(
        message=f"Invoice {invoice.id} generated for order {order_id}",
        service="BillingService"
        )

        return InvoiceResponseDTO(
            id=invoice.id,
            order_id=invoice.order_id,
            subtotal=float(invoice.subtotal),
            tax_percentage=float(invoice.tax_percentage),
            discount_type=invoice.discount_type,
            discount_value=float(invoice.discount_value),
            final_amount=float(invoice.final_amount)
        )

    @staticmethod
    def get_invoice(invoice_id):

        invoice = InvoiceRepository.get_by_id(
            invoice_id
        )

        if not invoice:
            raise NotFoundException(
                "Invoice not found"
            )

        return InvoiceResponseDTO(
            id=invoice.id,
            order_id=invoice.order_id,
            subtotal=float(invoice.subtotal),
            tax_percentage=float(invoice.tax_percentage),
            discount_type=invoice.discount_type,
            discount_value=float(invoice.discount_value),
            final_amount=float(invoice.final_amount)
        )
    @staticmethod
    def get_invoices():

        invoices = InvoiceRepository.get_all()

        return [
            InvoiceResponseDTO(
                id=invoice.id,
                order_id=invoice.order_id,
                subtotal=float(invoice.subtotal),
                tax_percentage=float(invoice.tax_percentage),
                discount_type=invoice.discount_type,
                discount_value=float(invoice.discount_value),
                final_amount=float(invoice.final_amount)
            )
            for invoice in invoices
        ]