from app.extensions.db import db
from app.models.base_model import BaseModel


class AppLog(BaseModel):
    __tablename__ = "app_logs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    level = db.Column(
        db.String(20),
        nullable=False
    )

    method = db.Column(
        db.String(20),
        nullable=True
    )

    endpoint = db.Column(
        db.String(255),
        nullable=True
    )

    message = db.Column(
        db.Text,
        nullable=False
    )
    service = db.Column(
    db.String(50),
    nullable=True
    )