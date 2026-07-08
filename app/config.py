from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Inventory Purchase & Vendor Management System"

    DATABASE_URL: str = "sqlite:///./inventory.db"

    SECRET_KEY: str = "inventory_secret_key"

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60


settings = Settings()