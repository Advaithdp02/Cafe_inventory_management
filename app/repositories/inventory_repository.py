from app.models.inventory import Inventory
from app.extensions.db import db


class InventoryRepository:

    @staticmethod
    def create(inventory):
        db.session.add(inventory)
        db.session.commit()
        return inventory

    @staticmethod
    def get_all():
        return Inventory.query.all()

    @staticmethod
    def get_by_id(item_id):
        return Inventory.query.get(item_id)

    @staticmethod
    def get_by_name(item_name):
        return Inventory.query.filter_by(
            item_name=item_name
        ).first()

    @staticmethod
    def update():
        db.session.commit()