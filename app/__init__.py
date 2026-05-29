from flask import Flask
import os
from app.extensions.db import db
from app.extensions.migrate import migrate
from app.routes.order_routes import order_bp
from app.routes.health_routes import health_bp
from app.routes.billing_routes import billing_bp
from app.routes.inventory_routes import inventory_bp

from dotenv import load_dotenv

load_dotenv()


def create_app():
    app = Flask(__name__)
    DB_USER=os.getenv("DB_USER")
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"postgresql://{DB_USER}@localhost:5432/cafe_db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)
    @app.route("/")
    def home():
        return {"message": "Cafe Management API"}
    from app.models import (
        Order,
        OrderItem,
        Invoice,
        Inventory,
    )
    app.register_blueprint(health_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(inventory_bp)
    return app