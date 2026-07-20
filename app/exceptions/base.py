from typing import Any, Dict, Optional
from fastapi import status

class BaseAppException(Exception):
    """
    Base exception class for all custom application errors.
    Requires an error code, message, and HTTP status code.
    """
    def __init__(
        self, 
        message: str, 
        error_code: str = "INTERNAL_SERVER_ERROR", 
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Optional[Any] = None
    ):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)
