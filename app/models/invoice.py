from app.extensions.db import db
from app.models.base_model import BaseModel


class Invoice(BaseModel):
    __tablename__ = "invoices"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id"),
        nullable=False,
        unique=True
    )

    subtotal = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    tax_percentage = db.Column(
        db.Numeric(5, 2),
        nullable=False
    )

    discount_type = db.Column(
        db.String(50),
        nullable=False
    )

    discount_value = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    final_amount = db.Column(
        db.Numeric(10, 2),
        nullable=False
    )

    order = db.relationship(
        "Order",
        back_populates="invoice"
    )
   