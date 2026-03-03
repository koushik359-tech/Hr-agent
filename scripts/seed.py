"""Seed the database with sample employees for testing."""

import sys
from pathlib import Path
from datetime import date

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import SessionLocal, engine, Base
from app.models.employee import Employee, EmploymentStatus, Department

SAMPLE_EMPLOYEES = [
    {
        "employee_id": "EMP-SEED0001",
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "alice.johnson@company.com",
        "personal_email": "alice.j@gmail.com",
        "phone": "+1-555-0101",
        "department": Department.ENGINEERING,
        "job_title": "Senior Software Engineer",
        "hire_date": date(2026, 3, 1),
        "start_date": date(2026, 3, 15),
        "status": EmploymentStatus.PENDING,
        "location": "San Francisco, CA",
        "is_remote": False,
        "salary": "$160,000",
    },
    {
        "employee_id": "EMP-SEED0002",
        "first_name": "Bob",
        "last_name": "Martinez",
        "email": "bob.martinez@company.com",
        "personal_email": "bob.m@gmail.com",
        "phone": "+1-555-0102",
        "department": Department.PRODUCT,
        "job_title": "Product Manager",
        "hire_date": date(2026, 3, 5),
        "start_date": date(2026, 3, 20),
        "status": EmploymentStatus.PENDING,
        "location": "New York, NY",
        "is_remote": True,
        "salary": "$145,000",
    },
    {
        "employee_id": "EMP-SEED0003",
        "first_name": "Carol",
        "last_name": "Williams",
        "email": "carol.williams@company.com",
        "personal_email": "carol.w@gmail.com",
        "phone": "+1-555-0103",
        "department": Department.DESIGN,
        "job_title": "UX Designer",
        "hire_date": date(2026, 2, 28),
        "start_date": date(2026, 3, 10),
        "status": EmploymentStatus.PENDING,
        "location": "Austin, TX",
        "is_remote": True,
        "salary": "$130,000",
    },
    {
        "employee_id": "EMP-SEED0004",
        "first_name": "David",
        "last_name": "Chen",
        "email": "david.chen@company.com",
        "department": Department.MARKETING,
        "job_title": "Marketing Analyst",
        "hire_date": date(2026, 3, 10),
        "start_date": date(2026, 4, 1),
        "status": EmploymentStatus.PENDING,
        "location": "Chicago, IL",
        "is_remote": False,
        "salary": "$95,000",
    },
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for emp_data in SAMPLE_EMPLOYEES:
            exists = db.query(Employee).filter(
                Employee.employee_id == emp_data["employee_id"]
            ).first()
            if not exists:
                db.add(Employee(**emp_data))
                print(f"  Added: {emp_data['first_name']} {emp_data['last_name']}")
            else:
                print(f"  Skipped (exists): {emp_data['first_name']} {emp_data['last_name']}")
        db.commit()
        print("\nSeed complete.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
