from jose import JWTError
from jose import jwt

from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials

from sqlalchemy.orm import Session

from app.config import settings
from app.database.database import get_db
from app.models.user import User


security = HTTPBearer()


def get_current_user(
    credential: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid Token"
    )

    token = credential.credentials
    try:

        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        raise credentials_exception

    return user

def admin_required(
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required."
        )

    return current_user

def purchase_access(
    current_user: User = Depends(get_current_user)
):

    if current_user.role not in [
        "Admin",
        "Store Manager"
    ]:
        raise HTTPException(
            status_code=403,
            detail="Permission Denied."
        )

    return current_user