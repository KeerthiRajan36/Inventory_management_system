from datetime import date

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field


class PurchaseOrderCreate(BaseModel):
    vendor_id: int

    product_name: str = Field(
        min_length=2,
        example="Dell Laptop"
    )

    quantity: int = Field(
        gt=0,
        example=5
    )

    unit_price: float = Field(
        gt=0,
        example=55000
    )

    expected_delivery_date: date


class PurchaseOrderUpdate(BaseModel):
    product_name: str | None = None

    quantity: int | None = Field(
        default=None,
        gt=0
    )

    unit_price: float | None = Field(
        default=None,
        gt=0
    )

    expected_delivery_date: date | None = None

    status: str | None = None


class PurchaseOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    expected_delivery_date: date
    status: str