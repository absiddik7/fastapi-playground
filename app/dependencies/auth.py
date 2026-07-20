from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlalchemy.orm import Session
from app.core.config import settings
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.token import TokenPayload
from app.exceptions.http import NotFoundException, BadRequestException

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"/api/v1/login"
)

def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise BadRequestException(
            message="Could not validate credentials", 
            error_code="INVALID_CREDENTIALS"
        )
        
    user = db.query(User).filter(User.id == int(token_data.sub)).first()
    if not user:
        raise NotFoundException(message="User not found", error_code="USER_NOT_FOUND")
    return user
