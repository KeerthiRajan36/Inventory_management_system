from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.vendor import Vendor
from app.schemas.vendor import (
    VendorCreate,
    VendorUpdate
)


class VendorService:

    @staticmethod
    def create_vendor(
        db: Session,
        vendor: VendorCreate
    ):

        email = (
            db.query(Vendor)
            .filter(Vendor.email == vendor.email)
            .first()
        )

        if email:
            raise HTTPException(
                status_code=400,
                detail="Vendor email already exists."
            )

        obj = Vendor(**vendor.model_dump())

        db.add(obj)
        db.commit()
        db.refresh(obj)

        return obj

    @staticmethod
    def get_all(db: Session):

        return (
            db.query(Vendor)
            .filter(Vendor.is_active == True)
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        vendor_id: int
    ):

        vendor = (
            db.query(Vendor)
            .filter(Vendor.id == vendor_id)
            .first()
        )

        if not vendor:
            raise HTTPException(
                status_code=404,
                detail="Vendor not found."
            )

        return vendor

    @staticmethod
    def update(
        db: Session,
        vendor_id: int,
        data: VendorUpdate
    ):

        vendor = VendorService.get_by_id(
            db,
            vendor_id
        )

        update_data = data.model_dump(
            exclude_unset=True
        )

        if "email" in update_data:
            exists = (
                db.query(Vendor)
                .filter(
                    Vendor.email == update_data["email"],
                    Vendor.id != vendor_id
                )
                .first()
            )

            if exists:
                raise HTTPException(
                    status_code=400,
                    detail="Email already exists."
                )

        for key, value in update_data.items():
            setattr(vendor, key, value)

        db.commit()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def soft_delete(
        db: Session,
        vendor_id: int
    ):

        vendor = VendorService.get_by_id(
            db,
            vendor_id
        )

        vendor.is_active = False

        db.commit()

        return {
            "message": "Vendor deleted successfully."
        }