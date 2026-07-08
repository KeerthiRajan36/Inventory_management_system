from fastapi import FastAPI

from app.config import settings
from app.database.database import Base, engine
from app.database.seed import seed_database
from app.models.user import User
from app.models.vendor import Vendor
from app.models.purchase_order import PurchaseOrder

from app.routers.auth_router import router as auth_router
from app.routers.vendor_router import router as vendor_router
from app.routers.purchase_order_router import router as purchase_order_router

from app.exceptions.handlers import register_exception_handlers

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
)


Base.metadata.create_all(bind=engine)

# seed_database()
register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(vendor_router)
app.include_router(purchase_order_router)


@app.get("/")
def home():

    return {
        "message": "Inventory Purchase & Vendor Management API"  
    }