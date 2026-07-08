from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from jose import jwt

from app.models.user import User
from app.schemas.auth import UserRegister, UserLogin
from app.utils.auth import (
    hash_password,
    verify_password,
    create_access_token
)
from app.config import settings


class AuthService:

    @staticmethod
    def register(db: Session, user: UserRegister):

        username_exists = (
            db.query(User)
            .filter(User.username == user.username)
            .first()
        )

        if username_exists:
            raise HTTPException(
                status_code=400,
                detail="Username already exists."
            )

        email_exists = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if email_exists:
            raise HTTPException(
                status_code=400,
                detail="Email already exists."
            )

        new_user = User(
            username=user.username,
            email=user.email,
            hashed_password=hash_password(user.password),
            role=user.role,
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    @staticmethod
    def login(db: Session, login: UserLogin):

        user = (
            db.query(User)
            .filter(User.username == login.username)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password."
            )

        if not verify_password(
            login.password,
            user.hashed_password
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password."
            )

        token = create_access_token(
            data={"sub": user.username}
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }