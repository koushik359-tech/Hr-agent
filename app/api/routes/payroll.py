from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payroll import PayrollRead, PayrollCreate, PayrollTaskCreate, PayrollTaskUpdate
from app.services import payroll_service

router = APIRouter(prefix="/payroll", tags=["payroll"])

@router.get("/{payroll_id}", response_model=PayrollRead)
def get_payroll(payroll_id: int, db: Session = Depends(get_db)):
    """Get a payroll by ID."""
    py = payroll_service.get_payroll(db, payroll_id)
    if not py:
        raise HTTPException(status_code=404, detail="Payroll not found")
    return py

@router.get("/", response_model=list[PayrollRead])
def list_payrolls(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    """List all payrolls."""
    py=payroll_service.list_payrolls(db, skip=skip, limit=limit)
    if not py:
        raise HTTPException(status_code=404, detail="No payrolls found")
    return py

@router.post("/", response_model=PayrollRead, status_code=201)
def create_payroll(data: PayrollCreate, db: Session = Depends(get_db)):
    """Create a new payroll."""
    py=payroll_service.create_payroll(db, data)
    return py

@router.post("/{payroll_id}/tasks", response_model=PayrollRead, status_code=201)
def create_payroll_task(payroll_id: int, data: PayrollTaskCreate, db: Session = Depends(get_db)):
    """Create a new payroll task."""
    py=payroll_service.create_payroll_task(db, payroll_id, data)
    return py

@router.patch("/{payroll_id}", response_model=PayrollRead)
def update_payroll(payroll_id: int, data: PayrollTaskUpdate, db: Session = Depends(get_db)):
    """Update a payroll."""
    py = payroll_service.update_payroll(db, payroll_id, data)
    if not py:
        raise HTTPException(status_code=404, detail="Payroll not found")
    return py
