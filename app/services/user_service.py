from fastapi import HTTPException
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate


def get_all_users(db: Session) -> list[User]:
    return db.query(User).all()


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user_data: UserCreate):
    if get_user_by_email(db, user_data.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=user_data.name,
        email=user_data.email,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user

    
    