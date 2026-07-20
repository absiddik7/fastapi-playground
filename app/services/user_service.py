import logging
from app.models.user import User
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate
from app.exceptions import UserAlreadyExistsException
from app.security import get_password_hash

logger = logging.getLogger(__name__)

def get_all_users(db: Session) -> list[User]:
    logger.info("Fetching all users")
    return db.query(User).all()


def get_user_by_email(db: Session, email: str) -> User | None:
    logger.debug(f"Fetching user by email: {email}")
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user_data: UserCreate):
    logger.info(f"Attempting to create user with email: {user_data.email}")
    if get_user_by_email(db, user_data.email):
        logger.warning(f"Failed to create user: Email '{user_data.email}' already exists.")
        raise UserAlreadyExistsException(user_data.email)

    user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=get_password_hash(user_data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user

    
    