import enum
from datetime import datetime

from sqlalchemy import String, DateTime, Enum, Text, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class PayrollStatus(str, enum.Enum):
    PENDING = "pending"
    VERIFIED = "verified"
    NEEDS_ATTENTION = "needs_attention"
    ERROR = "error"

class Payroll(Base):
    __tablename__ = "payrolls"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id"))
    status: Mapped[PayrollStatus] = mapped_column(Enum(PayrollStatus), default=PayrollStatus.PENDING)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    employee: Mapped["Employee"] = relationship(back_populates="payroll")
    tasks: Mapped[list["PayrollTask"]] = relationship(back_populates="payroll", order_by="PayrollTask.order")
    @property
    def progress_pct(self) -> float:
        if not self.tasks:
            return 0.0
        done = sum(1 for t in self.tasks if t.status == PayrollStatus.COMPLETED)
        return round((done / len(self.tasks)) * 100, 1)

class PayrollTask(Base):
    __tablename__ = "payroll_tasks"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    payroll_id: Mapped[int] = mapped_column(ForeignKey("payrolls.id"))
    name: Mapped[str] = mapped_column(String(300))
    description: Mapped[str | None] = mapped_column(Text)
    status: Mapped[PayrollStatus] = mapped_column(Enum(PayrollStatus), default=PayrollStatus.PENDING)
    order: Mapped[int] = mapped_column(Integer, default=0)
    result: Mapped[dict | None] = mapped_column(JSON)
    error_message: Mapped[str | None] = mapped_column(Text)
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    payroll: Mapped["Payroll"] = relationship(back_populates="tasks")

from app.models.employee import Employee      # noqa: E402



