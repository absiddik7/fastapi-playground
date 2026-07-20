from fastapi import Depends, status
from sqlalchemy.orm import Session
from app.services.user_service import get_all_users
from app.schemas.user import UserResponse
from fastapi import APIRouter
from app.database.dependencies import get_db
from app.models.user import User
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=list[UserResponse])
def get_user(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_users(db)

@router.get("/me", response_model=UserResponse)
def get_user_me(
    current_user: User = Depends(get_current_user)
):
    return current_user