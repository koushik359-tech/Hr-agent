from datetime import date, datetime
from pydantic import BaseModel, EmailStr, Field

from app.models.employee import EmploymentStatus, Department


class EmployeeBase(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: str = Field(max_length=255)
    personal_email: str | None = None
    phone: str | None = None
    department: Department
    job_title: str = Field(max_length=200)
    manager_id: int | None = None
    hire_date: date
    start_date: date
    location: str | None = None
    is_remote: bool = False
    salary: str | None = None


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None
    department: Department | None = None
    job_title: str | None = None
    manager_id: int | None = None
    location: str | None = None
    is_remote: bool | None = None
    status: EmploymentStatus | None = None


class EmployeeRead(EmployeeBase):
    id: int
    employee_id: str
    status: EmploymentStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
