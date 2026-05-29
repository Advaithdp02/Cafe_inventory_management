from app.extensions.db import db
from app.models.invoice import Invoice


class InvoiceRepository:

    @staticmethod
    def create(invoice: Invoice):
        db.session.add(invoice)
        db.session.commit()
        return invoice

    @staticmethod
    def get_by_id(invoice_id: int):
        return Invoice.query.get(invoice_id)
    @staticmethod
    def get_by_order_id(order_id):
        return Invoice.query.filter_by(order_id=order_id).first()
    @staticmethod
    def get_all():
        return Invoice.query.all()