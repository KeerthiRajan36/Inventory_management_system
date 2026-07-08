from datetime import date

from app.database.database import SessionLocal
from app.models.user import User
from app.models.vendor import Vendor
from app.models.purchase_order import PurchaseOrder

from app.utils.auth import hash_password


def seed_database():

    db = SessionLocal()

    try:

        # -------------------------
        # Users
        # -------------------------

        if db.query(User).count() == 0:

            admin = User(
                username="admin",
                email="admin@gmail.com",
                hashed_password=hash_password("Admin@123"),
                role="Admin",
                is_active=True
            )

            manager = User(
                username="manager",
                email="manager@gmail.com",
                hashed_password=hash_password("Manager@123"),
                role="Store Manager",
                is_active=True
            )

            db.add(admin)
            db.add(manager)
            db.commit()

        # -------------------------
        # Vendors
        # -------------------------

        if db.query(Vendor).count() == 0:

            vendors = [

                Vendor(
                    vendor_name="ABC Suppliers",
                    email="abc@gmail.com",
                    phone="9876543210",
                    address="Chennai",
                    is_active=True
                ),

                Vendor(
                    vendor_name="Global Electronics",
                    email="global@gmail.com",
                    phone="9876500000",
                    address="Bangalore",
                    is_active=True
                ),

                Vendor(
                    vendor_name="Office World",
                    email="office@gmail.com",
                    phone="9999999999",
                    address="Hyderabad",
                    is_active=False
                )

            ]

            db.add_all(vendors)
            db.commit()

        # -------------------------
        # Purchase Orders
        # -------------------------

        if db.query(PurchaseOrder).count() == 0:

            orders = [

                PurchaseOrder(
                    vendor_id=1,
                    product_name="Dell Laptop",
                    quantity=10,
                    unit_price=55000,
                    total_amount=550000,
                    expected_delivery_date=date(2026, 8, 1),
                    status="Pending"
                ),

                PurchaseOrder(
                    vendor_id=1,
                    product_name="HP Desktop",
                    quantity=5,
                    unit_price=45000,
                    total_amount=225000,
                    expected_delivery_date=date(2026, 8, 5),
                    status="Approved"
                ),

                PurchaseOrder(
                    vendor_id=2,
                    product_name="Keyboard",
                    quantity=100,
                    unit_price=900,
                    total_amount=90000,
                    expected_delivery_date=date(2026, 8, 10),
                    status="Received"
                )

            ]

            db.add_all(orders)
            db.commit()

        print("Database Seeded Successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()