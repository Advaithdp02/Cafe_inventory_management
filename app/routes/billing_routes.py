from flask import Blueprint, request, jsonify

from app.services.billing_service import BillingService
from app.dtos.invoice_dto import GenerateInvoiceDTO


billing_bp = Blueprint(
    "billing",
    __name__,
    url_prefix="/billing"
)
@billing_bp.post("/generate/<int:order_id>")
def generate_invoice(order_id):

    dto = GenerateInvoiceDTO(
        **request.get_json()
    )

    invoice = BillingService.generate_invoice(
        order_id,
        dto
    )

    return jsonify(
        {
            "success": True,
            "message": "Invoice generated",
            "data": invoice.model_dump()
        }
    ), 201
@billing_bp.get("/<int:invoice_id>")
def get_invoice(invoice_id):

    invoice = BillingService.get_invoice(
        invoice_id
    )

    return jsonify(
        {
            "success": True,
            "data": invoice.model_dump()
        }
    )
@billing_bp.get("")
def get_invoices():

    invoices = BillingService.get_invoices()

    return jsonify(
        {
            "success": True,
            "count": len(invoices),
            "data": [
                invoice.model_dump()
                for invoice in invoices
            ]
        }
    ), 200