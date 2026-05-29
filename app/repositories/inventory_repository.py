from app.extensions.db import db
from app.models.inventory import Inventory


class InventoryRepository:

    @staticmethod
    def create(item: Inventory):
        db.session.add(item)
        db.session.commit()
        return item

    @staticmethod
    def get_by_name(name: str):
        return Inventory.query.filter_by(
            item_name=name
        ).first()

    @staticmethod
    def get_all():
        return Inventory.query.all()

    @staticmethod
    def update():
        db.session.commit()