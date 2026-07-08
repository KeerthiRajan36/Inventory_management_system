from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.purchase_order import PurchaseOrder
from app.models.vendor import Vendor

from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderUpdate
)

class PurchaseOrderService:

    @staticmethod
    def create_order(
        db: Session,
        order: PurchaseOrderCreate
    ):

        vendor = (
            db.query(Vendor)
            .filter(
                Vendor.id == order.vendor_id
            )
            .first()
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        if not vendor.is_active:
            raise HTTPException(
                status_code=400,
                detail="Inactive vendor."
            )

        total = (
            order.quantity *
            order.unit_price
        )

        new_order = PurchaseOrder(
            vendor_id=order.vendor_id,
            product_name=order.product_name,
            quantity=order.quantity,
            unit_price=order.unit_price,
            total_amount=total,
            expected_delivery_date=order.expected_delivery_date,
            status="Pending"
        )

        db.add(new_order)
        db.commit()
        db.refresh(new_order)

        return new_order
    
    @staticmethod
    def get_all(
        db: Session,
        page: int = 1,
        limit: int = 10,
        status: str = None,
        product: str = None
    ):

        query = db.query(PurchaseOrder)

        if status:
            query = query.filter(
                PurchaseOrder.status == status
            )

        if product:
            query = query.filter(
                PurchaseOrder.product_name.ilike(
                    f"%{product}%"
                )
            )

        total = query.count()

        orders = (
            query.offset(
                (page - 1) * limit
            )
            .limit(limit)
            .all()
        )

        return {
            "page": page,
            "limit": limit,
            "total": total,
            "data": orders
        }
    
    @staticmethod
    def get_by_id(
        db: Session,
        order_id: int
    ):

        order = (
            db.query(PurchaseOrder)
            .filter(
                PurchaseOrder.id == order_id
            )
            .first()
        )

        if not order:
            raise HTTPException(
                status_code=404,
                detail="Order not found."
            )

        return order
    
    @staticmethod
    def update(
        db: Session,
        order_id: int,
        data: PurchaseOrderUpdate
    ):

        order = PurchaseOrderService.get_by_id(
            db,
            order_id
        )

        if order.status == "Received":
            raise HTTPException(
                status_code=400,
                detail="Received orders cannot be edited."
            )

        update_data = data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(order, key, value)

        if (
            "quantity" in update_data or
            "unit_price" in update_data
        ):
            order.total_amount = (
                order.quantity *
                order.unit_price
            )

        db.commit()
        db.refresh(order)

        return order
    
    @staticmethod
    def vendor_history(
        db: Session,
        vendor_id: int
    ):

        vendor = (
            db.query(Vendor)
            .filter(
                Vendor.id == vendor_id
            )
            .first()
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        return (
            db.query(PurchaseOrder)
            .filter(
                PurchaseOrder.vendor_id == vendor_id
            )
            .all()
        )