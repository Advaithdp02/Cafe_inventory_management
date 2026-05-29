from pydantic import BaseModel

from app.enums.discount_type import DiscountType


class GenerateInvoiceDTO(BaseModel):
    tax_percentage: float
    discount_type: DiscountType
    discount_value: float
class InvoiceResponseDTO(BaseModel):
    id: int
    order_id: int
    subtotal: float
    tax_percentage: float
    discount_type: str
    discount_value: float
    final_amount: float