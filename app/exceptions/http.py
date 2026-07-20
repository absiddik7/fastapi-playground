from fastapi import status
from app.exceptions.base import BaseAppException

class BadRequestException(BaseAppException):
    def __init__(self, message: str, error_code: str = "BAD_REQUEST", details=None):
        super().__init__(
            message=message, 
            error_code=error_code, 
            status_code=status.HTTP_400_BAD_REQUEST,
            details=details
        )

class NotFoundException(BaseAppException):
    def __init__(self, message: str, error_code: str = "NOT_FOUND", details=None):
        super().__init__(
            message=message, 
            error_code=error_code, 
            status_code=status.HTTP_404_NOT_FOUND,
            details=details
        )
