from typing import Any

from pydantic import BaseModel, ConfigDict


class BaseDTO(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )


class ApiResponseDTO(BaseDTO):
    success: bool
    message: str
    data: Any = None


class ErrorResponseDTO(BaseDTO):
    success: bool = False
    message: str