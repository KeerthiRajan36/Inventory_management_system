from typing import Optional

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderUpdate,
    PurchaseOrderResponse
)

from app.services.purchase_order_service import PurchaseOrderService

from app.utils.dependencies import purchase_access


router = APIRouter(
    prefix="/purchase-orders",
    tags=["Purchase Orders"]
)

@router.post(
    "",
    response_model=PurchaseOrderResponse
)
def create_order(
    order: PurchaseOrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(purchase_access)
):
    return PurchaseOrderService.create_order(
        db,
        order
    )

@router.get("")
def get_orders(
    page: int = 1,
    limit: int = 10,
    status: Optional[str] = None,
    product: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user=Depends(purchase_access)
):

    return PurchaseOrderService.get_all(
        db,
        page,
        limit,
        status,
        product
    )

@router.get(
    "/{order_id}",
    response_model=PurchaseOrderResponse
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(purchase_access)
):

    return PurchaseOrderService.get_by_id(
        db,
        order_id
    )

@router.put(
    "/{order_id}",
    response_model=PurchaseOrderResponse
)
def update_order(
    order_id: int,
    order: PurchaseOrderUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(purchase_access)
):

    return PurchaseOrderService.update(
        db,
        order_id,
        order
    )

@router.get(
    "/vendor/{vendor_id}"
)
def vendor_history(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(purchase_access)
):

    return PurchaseOrderService.vendor_history(
        db,
        vendor_id
    )