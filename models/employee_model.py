from typing import Literal, Optional

from pydantic import BaseModel, Field


class Employee(BaseModel):
    id: Optional[int] = None
    request_id: int
    employee_name: str
    leave_type: str
    days: int = Field(gt=0)
    status: Literal["pending", "approved", "rejected"] = "pending"