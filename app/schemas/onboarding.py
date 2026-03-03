from datetime import datetime
from pydantic import BaseModel

from app.models.onboarding import OnboardingStatus, TaskStatus, TaskCategory


class OnboardingTaskRead(BaseModel):
    id: int
    category: TaskCategory
    name: str
    description: str | None
    status: TaskStatus
    order: int
    result: dict | None
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None

    model_config = {"from_attributes": True}


class OnboardingRead(BaseModel):
    id: int
    employee_id: int
    status: OnboardingStatus
    started_at: datetime | None
    completed_at: datetime | None
    notes: str | None
    progress_pct: float
    tasks: list[OnboardingTaskRead]
    created_at: datetime

    model_config = {"from_attributes": True}


class OnboardingStart(BaseModel):
    employee_id: int


class AgentChatRequest(BaseModel):
    message: str
    employee_id: int | None = None


class AgentChatResponse(BaseModel):
    reply: str
    actions_taken: list[str] = []
    onboarding_status: OnboardingRead | None = None
