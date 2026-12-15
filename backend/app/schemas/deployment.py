from pydantic import BaseModel


class DeploymentResponse(BaseModel):
    success: bool
    return_code: int
    output: str
    error: str
