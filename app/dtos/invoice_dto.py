from pydantic import BaseModel
from typing import Literal


class GenerateInvoiceDTO(BaseModel):
    tax_percentage: float
    discount_type: Literal["fixed", "percentage"]
    discount_value: float