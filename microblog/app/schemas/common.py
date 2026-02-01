from pydantic import BaseModel

class OkResponse(BaseModel):
    result: bool = True

class ResultResponse(BaseModel):
    result: bool = True


class SuccessResponse(BaseModel):
    result: bool = True


class ErrorResponse(BaseModel):
    result: bool = False
    error_type: str
    error_message: str
