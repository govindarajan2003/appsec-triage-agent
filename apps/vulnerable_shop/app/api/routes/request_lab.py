from typing import Annotated
from fastapi import APIRouter, Header
from pydantic import BaseModel, Field

router = APIRouter(prefix="/lab", tags=["lab"])

class InspectPayload(BaseModel):
    message: str
    count: int = Field(gt=0)


@router.post("/inspect")
def inspect_request(
        payload : InspectPayload,
        source : str = "unknown",
        x_lab_client : Annotated[str | None, Header()] = None
):
    return {
        "source": source,
        "client": x_lab_client,
        "message": payload.message,
        "count": payload.count
    }