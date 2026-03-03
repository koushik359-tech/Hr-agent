"""Database query tools for the onboarding agent."""

from langchain_core.tools import tool

from app.database import SessionLocal
from app.services import employee_service, onboarding_service


@tool
def fetch_employee_by_id(employee_id: int) -> dict:
    """Look up an employee by their database ID. Returns employee details."""
    with SessionLocal() as db:
        emp = employee_service.get_employee(db, employee_id)
        if not emp:
            return {"error": f"No employee found with id {employee_id}"}
        return {
            "id": emp.id,
            "employee_id": emp.employee_id,
            "name": emp.full_name,
            "email": emp.email,
            "department": emp.department.value,
            "job_title": emp.job_title,
            "hire_date": str(emp.hire_date),
            "start_date": str(emp.start_date),
            "status": emp.status.value,
            "manager_id": emp.manager_id,
            "location": emp.location,
            "is_remote": emp.is_remote,
        }


@tool
def list_all_employees() -> list[dict]:
    """List all employees in the database."""
    with SessionLocal() as db:
        employees = employee_service.list_employees(db)
        return [
            {
                "id": e.id,
                "employee_id": e.employee_id,
                "name": e.full_name,
                "email": e.email,
                "department": e.department.value,
                "status": e.status.value,
                "start_date": str(e.start_date),
            }
            for e in employees
        ]


@tool
def fetch_onboarding_status(employee_id: int) -> dict:
    """Get onboarding status and tasks for an employee."""
    with SessionLocal() as db:
        ob = onboarding_service.get_onboarding(db, employee_id)
        if not ob:
            return {"error": "No onboarding record found", "employee_id": employee_id}
        return {
            "onboarding_id": ob.id,
            "status": ob.status.value,
            "progress_pct": ob.progress_pct,
            "tasks": [
                {
                    "id": t.id,
                    "name": t.name,
                    "category": t.category.value,
                    "status": t.status.value,
                    "order": t.order,
                }
                for t in ob.tasks
            ],
        }


@tool
def initialize_and_start_onboarding(employee_id: int) -> dict:
    """Create onboarding record with all tasks and start it immediately."""
    with SessionLocal() as db:
        ob = onboarding_service.create_and_start_onboarding(db, employee_id)
        return {
            "onboarding_id": ob.id,
            "employee_id": employee_id,
            "status": ob.status.value,
            "task_count": len(ob.tasks),
        }


@tool
def get_next_task(onboarding_id: int) -> dict:
    """Get the next pending task in the onboarding sequence."""
    with SessionLocal() as db:
        task = onboarding_service.get_next_pending_task(db, onboarding_id)
        if not task:
            return {"message": "All tasks done", "onboarding_id": onboarding_id}
        return {
            "task_id": task.id,
            "name": task.name,
            "category": task.category.value,
            "description": task.description,
            "order": task.order,
        }


@tool
def complete_onboarding_task(task_id: int, result: dict | None = None, error: str | None = None) -> dict:
    """Mark a task as completed (or failed if error is provided)."""
    with SessionLocal() as db:
        task = onboarding_service.complete_task(db, task_id, result=result, error=error)
        return {
            "task_id": task.id,
            "name": task.name,
            "status": task.status.value,
        }
