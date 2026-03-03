import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.employee import Employee, EmploymentStatus
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


def generate_employee_id() -> str:
    return f"EMP-{uuid.uuid4().hex[:8].upper()}"


def get_employee(db: Session, employee_id: int) -> Employee | None:
    return db.query(Employee).filter(Employee.id == employee_id).first()


def get_employee_by_email(db: Session, email: str) -> Employee | None:
    return db.query(Employee).filter(Employee.email == email).first()


def list_employees(db: Session, skip: int = 0, limit: int = 50) -> list[Employee]:
    return db.query(Employee).offset(skip).limit(limit).all()


def create_employee(db: Session, data: EmployeeCreate) -> Employee:
    emp = Employee(
        employee_id=generate_employee_id(),
        **data.model_dump(),
        status=EmploymentStatus.PENDING,
    )
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp


def update_employee(db: Session, employee_id: int, data: EmployeeUpdate) -> Employee | None:
    emp = get_employee(db, employee_id)
    if not emp:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(emp, field, value)
    emp.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(emp)
    return emp
