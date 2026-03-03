from datetime import datetime
from sqlalchemy.orm import Session

from app.models.payroll import Payroll, PayrollTask, PayrollStatus
from app.schemas.payroll import PayrollCreate, PayrollTaskCreate, PayrollTaskUpdate


def get_payroll(db: Session, payroll_id: int) -> Payroll | None:
    """Get a payroll by ID."""
    return db.query(Payroll).filter(Payroll.id == payroll_id).first()


def list_payrolls(db: Session, skip: int = 0, limit: int = 50) -> list[Payroll]:
    """List all payrolls."""
    return db.query(Payroll).offset(skip).limit(limit).all()


def create_payroll(db: Session, data: PayrollCreate) -> Payroll:
    """Create a new payroll with tasks."""
    payroll = Payroll(
        employee_id=data.employee_id,
        status=data.status,
    )
    db.add(payroll)
    db.flush()  # Flush to get the payroll ID
    
    # Create tasks
    for task_data in data.tasks:
        task = PayrollTask(
            payroll_id=payroll.id,
            name=task_data.name,
            description=task_data.description,
            order=task_data.order,
            status=PayrollStatus.PENDING,
        )
        db.add(task)
    
    db.commit()
    db.refresh(payroll)
    return payroll


def create_payroll_task(db: Session, payroll_id: int, data: PayrollTaskCreate) -> Payroll:
    """Create a new task for an existing payroll."""
    payroll = get_payroll(db, payroll_id)
    if not payroll:
        return None
    
    task = PayrollTask(
        payroll_id=payroll_id,
        name=data.name,
        description=data.description,
        order=data.order,
        status=PayrollStatus.PENDING,
    )
    db.add(task)
    db.commit()
    db.refresh(payroll)
    return payroll


def update_payroll(db: Session, payroll_id: int, data: PayrollTaskUpdate) -> Payroll | None:
    """Update a payroll task."""
    payroll = get_payroll(db, payroll_id)
    if not payroll:
        return None
    
    # Note: This updates the first task, which might not be the intended behavior
    # You may want to add a task_id parameter to update a specific task
    if payroll.tasks:
        task = payroll.tasks[0]
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(task, field, value)
        if data.status == PayrollStatus.VERIFIED:
            task.completed_at = datetime.utcnow()
    
    payroll.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(payroll)
    return payroll