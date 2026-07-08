from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.vendor import (
    VendorCreate,
    VendorUpdate,
    VendorResponse
)

from app.services.vendor_service import VendorService

from app.utils.dependencies import admin_required


router = APIRouter(
    prefix="/vendors",
    tags=["Vendor Management"]
)


@router.post(
    "",
    response_model=VendorResponse
)
def create_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return VendorService.create_vendor(
        db,
        vendor
    )


@router.get(
    "",
    response_model=list[VendorResponse]
)
def get_all_vendors(
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return VendorService.get_all(db)


@router.get(
    "/{vendor_id}",
    response_model=VendorResponse
)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return VendorService.get_by_id(
        db,
        vendor_id
    )


@router.put(
    "/{vendor_id}",
    response_model=VendorResponse
)
def update_vendor(
    vendor_id: int,
    vendor: VendorUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return VendorService.update(
        db,
        vendor_id,
        vendor
    )


@router.delete(
    "/{vendor_id}"
)
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_required)
):
    return VendorService.soft_delete(
        db,
        vendor_id
    )