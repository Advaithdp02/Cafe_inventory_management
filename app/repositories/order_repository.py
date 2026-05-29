from app.extensions.db import db
from app.models.order import Order


class OrderRepository:

    @staticmethod
    def create(order: Order):
        db.session.add(order)
        db.session.commit()
        return order

    @staticmethod
    def get_by_id(order_id: int):
        return Order.query.get(order_id)

    @staticmethod
    def get_all():
        return Order.query.all()

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(order: Order):
        db.session.delete(order)
        db.session.commit()