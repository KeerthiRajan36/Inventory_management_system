from enum import Enum


class UserRole(str, Enum):
    ADMIN = "Admin"
    STORE_MANAGER = "Store Manager"


class PurchaseStatus(str, Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    RECEIVED = "Received"
    CANCELLED = "Cancelled"