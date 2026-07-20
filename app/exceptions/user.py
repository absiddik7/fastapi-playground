from app.exceptions.http import BadRequestException, NotFoundException

class UserAlreadyExistsException(BadRequestException):
    def __init__(self, email: str):
        super().__init__(
            message=f"A user with email '{email}' already exists.",
            error_code="USER_ALREADY_EXISTS",
        )

class UserNotFoundException(NotFoundException):
    def __init__(self, user_id: int):
        super().__init__(
            message=f"User with ID {user_id} not found.",
            error_code="USER_NOT_FOUND"
        )
