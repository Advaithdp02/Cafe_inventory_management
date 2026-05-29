from app.extensions.db import db
from app.models.base_model import BaseModel


class Inventory(BaseModel):
    __tablename__ = "inventory"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    item_name = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    quantity = db.Column(
        db.Integer,
        nullable=False,
        default=0
    )