class AppException(Exception):
    """Base exception class for all custom application errors."""
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class EmailAlreadyRegisteredException(AppException):
    """Raised when trying to register an email that already exists."""
    def __init__(self, email: str):
        super().__init__(
            message=f"Email '{email}' is already registered.",
            status_code=400
        )


class UserNotFoundException(AppException):
    """Raised when a requested user is not found."""
    def __init__(self, user_id: int):
        super().__init__(
            message=f"User with ID {user_id} not found.",
            status_code=404
        )
