from datetime import datetime
from pydantic import BaseModel      

from app.models.payroll import PayrollStatus

class PayrollTaskRead(BaseModel):
    id: int
    name: str
    description: str | None
    status: PayrollStatus
    order: int
    result: dict | None
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None

    model_config = {"from_attributes": True}

class PayrollTaskCreate(BaseModel):
    name: str
    description: str | None
    order: int
    model_config = {"from_attributes": True}

class PayrollRead(BaseModel):
    id: int
    employee_id: int
    status: PayrollStatus
    created_at: datetime
    updated_at: datetime
    # progress_pct: float
    tasks: list[PayrollTaskRead]

    model_config = {"from_attributes": True}

class PayrollCreate(BaseModel):
    employee_id: int
    status: PayrollStatus
    tasks: list[PayrollTaskCreate]
    model_config = {"from_attributes": True}

class PayrollTaskUpdate(BaseModel):
    status: PayrollStatus
    result: dict | None
    error_message: str | None
    model_config = {"from_attributes": True}
