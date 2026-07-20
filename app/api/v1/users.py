from fastapi import Depends, status
from sqlalchemy.orm import Session
from app.services.user_service import create_user, get_all_users
from app.schemas.user import UserCreate, UserResponse
from fastapi import APIRouter
from app.database.dependencies import get_db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/", response_model=list[UserResponse])
def get_user(db: Session = Depends(get_db)):
    return get_all_users(db)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def add_user(
    user: UserCreate,
    db: Session = Depends(get_db),
): 
    return create_user(db, user)