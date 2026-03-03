"""Onboarding endpoints — simple and direct."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.onboarding import OnboardingRead, OnboardingStart
from app.services import onboarding_service

router = APIRouter(prefix="/onboarding", tags=["onboarding"])


@router.get("/{employee_id}", response_model=OnboardingRead)
def get_onboarding(employee_id: int, db: Session = Depends(get_db)):
    """Get onboarding status for an employee."""
    ob = onboarding_service.get_onboarding(db, employee_id)
    if not ob:
        raise HTTPException(status_code=404, detail="No onboarding found")
    return ob


@router.post("/start/{employee_id}", response_model=OnboardingRead, status_code=201)
def start_onboarding(employee_id: int, db: Session = Depends(get_db)):
    """Create onboarding and start it immediately for an employee. Just pass the employee ID."""
    ob = onboarding_service.create_and_start_onboarding(db, employee_id)
    return ob
