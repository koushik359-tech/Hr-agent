import enum
from datetime import datetime

from sqlalchemy import String, DateTime, Enum, Text, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class OnboardingStatus(str, enum.Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"


class TaskStatus(str, enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class TaskCategory(str, enum.Enum):
    DATA_VERIFICATION = "data_verification"
    DOCUMENT_GENERATION = "document_generation"
    IT_PROVISIONING = "it_provisioning"
    COMPLIANCE = "compliance"
    BENEFITS_ENROLLMENT = "benefits_enrollment"
    TRAINING = "training"
    EQUIPMENT = "equipment"
    TEAM_INTRODUCTION = "team_introduction"
    ORIENTATION = "orientation"
    PAYROLL = "payroll"
    WELCOME = "welcome"


class Onboarding(Base):
    __tablename__ = "onboardings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id"), unique=True)
    status: Mapped[OnboardingStatus] = mapped_column(
        Enum(OnboardingStatus), default=OnboardingStatus.NOT_STARTED
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    employee: Mapped["Employee"] = relationship(back_populates="onboarding")
    tasks: Mapped[list["OnboardingTask"]] = relationship(
        back_populates="onboarding", order_by="OnboardingTask.order"
    )

    @property
    def progress_pct(self) -> float:
        if not self.tasks:
            return 0.0
        done = sum(1 for t in self.tasks if t.status == TaskStatus.COMPLETED)
        return round((done / len(self.tasks)) * 100, 1)


class OnboardingTask(Base):
    __tablename__ = "onboarding_tasks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    onboarding_id: Mapped[int] = mapped_column(ForeignKey("onboardings.id"))
    category: Mapped[TaskCategory] = mapped_column(Enum(TaskCategory))
    name: Mapped[str] = mapped_column(String(300))
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus), default=TaskStatus.PENDING)
    order: Mapped[int] = mapped_column(Integer, default=0)
    result: Mapped[dict | None] = mapped_column(JSON)
    error_message: Mapped[str | None] = mapped_column(Text)
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)

    onboarding: Mapped["Onboarding"] = relationship(back_populates="tasks")


from app.models.employee import Employee  # noqa: E402
