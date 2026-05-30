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
    """
    Generate Invoice
    ---
    tags:
      - Billing

    parameters:
      - name: order_id
        in: path
        type: integer
        required: true
        description: Order ID

      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            tax_percentage:
              type: number
              example: 18
            discount_type:
              type: string
              example: percentage
            discount_value:
              type: number
              example: 10

    responses:
      201:
        description: Invoice generated successfully
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            message:
              type: string
              example: Invoice generated
            data:
              type: object

      400:
        description: Invoice already exists or invalid request

      404:
        description: Order not found
    """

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
    """
    Get Invoice By ID
    ---
    tags:
      - Billing

    parameters:
      - name: invoice_id
        in: path
        type: integer
        required: true
        description: Invoice ID

    responses:
      200:
        description: Invoice details
        schema:
          type: object
          properties:
            success:
              type: boolean
              example: true
            data:
              type: object

      404:
        description: Invoice not found
    """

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
    """
    Get All Invoices
    ---
    tags:
      - Billing

    responses:
      200:
        description: List of invoices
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