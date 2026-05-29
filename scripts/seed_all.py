from app import create_app
from app.extensions.db import db

from app.models.inventory import Inventory
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.invoice import Invoice

app = create_app()

inventory_data = [
    ("Arabica Beans", 50),
    ("Robusta Beans", 40),
    ("Milk", 120),
    ("Oat Milk", 30),
    ("Almond Milk", 25),
    ("Chocolate Syrup", 20),
    ("Caramel Syrup", 18),
    ("Vanilla Syrup", 22),
    ("Hazelnut Syrup", 15),
    ("Sugar", 200),
    ("Brown Sugar", 80),
    ("Tea Leaves", 60),
    ("Green Tea", 45),
    ("Paper Cups", 500),
    ("Cup Lids", 500),
    ("Brownies", 35),
    ("Cheesecake", 20),
    ("Croissants", 40),
    ("Muffins", 30),
    ("Whipped Cream", 25),
]

orders_data = [
    ("Advaith", "pending", 480),
    ("Rahul", "preparing", 350),
    ("Ananya", "done", 620),
    ("Rohan", "pending", 290),
    ("Priya", "done", 540),
    ("Karthik", "preparing", 780),
    ("Sneha", "done", 320),
    ("Arjun", "pending", 450),
    ("Meera", "preparing", 680),
    ("Vikram", "done", 390),
]

order_items_data = [
    (1, "Cappuccino", 2, 180),
    (1, "Brownie", 1, 120),

    (2, "Latte", 1, 200),
    (2, "Croissant", 1, 150),

    (3, "Espresso", 2, 150),
    (3, "Cheesecake", 2, 160),

    (4, "Americano", 1, 140),
    (4, "Muffin", 1, 150),

    (5, "Mocha", 2, 210),
    (5, "Brownie", 1, 120),

    (6, "Cold Coffee", 3, 220),
    (6, "Cheesecake", 1, 120),

    (7, "Green Tea", 2, 110),
    (7, "Muffin", 1, 100),

    (8, "Flat White", 2, 175),
    (8, "Croissant", 1, 100),

    (9, "Latte", 2, 220),
    (9, "Cheesecake", 1, 240),

    (10, "Espresso", 1, 150),
    (10, "Brownie", 2, 120),
]

invoice_data = [
    {
        "order_id": 3,
        "subtotal": 620,
        "tax_percentage": 10,
        "discount_type": "fixed",
        "discount_value": 50,
        "final_amount": 632
    },
    {
        "order_id": 5,
        "subtotal": 540,
        "tax_percentage": 10,
        "discount_type": "percentage",
        "discount_value": 5,
        "final_amount": 564.3
    },
    {
        "order_id": 7,
        "subtotal": 320,
        "tax_percentage": 10,
        "discount_type": "fixed",
        "discount_value": 20,
        "final_amount": 332
    },
    {
        "order_id": 9,
        "subtotal": 680,
        "tax_percentage": 10,
        "discount_type": "percentage",
        "discount_value": 10,
        "final_amount": 673.2
    },
    {
        "order_id": 10,
        "subtotal": 390,
        "tax_percentage": 10,
        "discount_type": "fixed",
        "discount_value": 25,
        "final_amount": 404
    }
]

with app.app_context():

    db.session.query(Invoice).delete()
    db.session.query(OrderItem).delete()
    db.session.query(Order).delete()
    db.session.query(Inventory).delete()

    db.session.commit()

    print("Seeding inventory...")

    for name, quantity in inventory_data:
        db.session.add(
            Inventory(
                item_name=name,
                quantity=quantity
            )
        )

    print("Seeding orders...")

    for customer, status, total in orders_data:
        db.session.add(
            Order(
                customer_name=customer,
                status=status,
                total_amount=total
            )
        )

    db.session.commit()

    print("Seeding order items...")

    for order_id, item_name, quantity, price in order_items_data:
        db.session.add(
            OrderItem(
                order_id=order_id,
                item_name=item_name,
                quantity=quantity,
                price=price
            )
        )

    print("Seeding invoices...")

    for invoice in invoice_data:
        db.session.add(
            Invoice(
                order_id=invoice["order_id"],
                subtotal=invoice["subtotal"],
                tax_percentage=invoice["tax_percentage"],
                discount_type=invoice["discount_type"],
                discount_value=invoice["discount_value"],
                final_amount=invoice["final_amount"]
            )
        )

    db.session.commit()

    print("Database seeded successfully")