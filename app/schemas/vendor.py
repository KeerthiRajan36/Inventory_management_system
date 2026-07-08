from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import EmailStr
from pydantic import Field


class VendorCreate(BaseModel):
    vendor_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    phone: str = Field(
        example="9876543210"
    )

    address: str = Field(
        example="Chennai"
    )


class VendorUpdate(BaseModel):
    vendor_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    address: str | None = None
    is_active: bool | None = None


class VendorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vendor_name: str
    email: str
    phone: str
    address: str
    is_active: bool