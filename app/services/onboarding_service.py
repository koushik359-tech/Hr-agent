from datetime import datetime

from sqlalchemy.orm import Session

from app.models.employee import Employee, EmploymentStatus
from app.models.onboarding import (
    Onboarding,
    OnboardingTask,
    OnboardingStatus,
    TaskStatus,
    TaskCategory,
)

STANDARD_ONBOARDING_TASKS = [
    {
        "order": 1,
        "category": TaskCategory.DATA_VERIFICATION,
        "name": "Verify employee data completeness",
        "description": "Check that all required employee fields (name, email, department, role, start date) are filled and valid.",
    },
    {
        "order": 2,
        "category": TaskCategory.DOCUMENT_GENERATION,
        "name": "Generate offer letter",
        "description": "Create a formal offer letter with role, compensation, and start date details.",
    },
    {
        "order": 3,
        "category": TaskCategory.COMPLIANCE,
        "name": "Prepare compliance documents",
        "description": "Generate NDA, I-9, W-4, and company policy acknowledgement forms.",
    },
    {
        "order": 4,
        "category": TaskCategory.IT_PROVISIONING,
        "name": "Create corporate email account",
        "description": "Provision a corporate email address for the new hire.",
    },
    {
        "order": 5,
        "category": TaskCategory.IT_PROVISIONING,
        "name": "Set up software access",
        "description": "Grant access to Slack, Jira, GitHub, Confluence, and department-specific tools.",
    },
    {
        "order": 6,
        "category": TaskCategory.EQUIPMENT,
        "name": "Assign equipment and hardware",
        "description": "Order laptop, monitor, peripherals, and arrange delivery or desk setup.",
    },
    {
        "order": 7,
        "category": TaskCategory.PAYROLL,
        "name": "Set up payroll",
        "description": "Add employee to payroll system with bank details and tax information.",
    },
    {
        "order": 8,
        "category": TaskCategory.BENEFITS_ENROLLMENT,
        "name": "Initiate benefits enrollment",
        "description": "Enroll employee in health insurance, 401k, and other benefit programs.",
    },
    {
        "order": 9,
        "category": TaskCategory.TRAINING,
        "name": "Enroll in mandatory training",
        "description": "Register for security awareness, harassment prevention, and company culture training.",
    },
    {
        "order": 10,
        "category": TaskCategory.ORIENTATION,
        "name": "Schedule orientation session",
        "description": "Book a first-day orientation covering company overview, team intros, and office tour.",
    },
    {
        "order": 11,
        "category": TaskCategory.TEAM_INTRODUCTION,
        "name": "Assign buddy / mentor",
        "description": "Pair the new hire with an experienced team member for their first 90 days.",
    },
    {
        "order": 12,
        "category": TaskCategory.WELCOME,
        "name": "Send welcome email and notify team",
        "description": "Send a personalized welcome email to the new hire and notify their manager and team.",
    },
]


def get_onboarding(db: Session, employee_id: int) -> Onboarding | None:
    return db.query(Onboarding).filter(Onboarding.employee_id == employee_id).first()


def get_onboarding_by_id(db: Session, onboarding_id: int) -> Onboarding | None:
    return db.query(Onboarding).filter(Onboarding.id == onboarding_id).first()


def create_onboarding(db: Session, employee_id: int) -> Onboarding:
    """Initialize an onboarding record with all standard tasks."""
    existing = get_onboarding(db, employee_id)
    if existing:
        return existing

    onboarding = Onboarding(
        employee_id=employee_id,
        status=OnboardingStatus.NOT_STARTED,
    )
    db.add(onboarding)
    db.flush()

    for task_def in STANDARD_ONBOARDING_TASKS:
        task = OnboardingTask(onboarding_id=onboarding.id, **task_def)
        db.add(task)

    db.commit()
    db.refresh(onboarding)
    return onboarding


def start_onboarding(db: Session, onboarding_id: int) -> Onboarding:
    ob = get_onboarding_by_id(db, onboarding_id)
    ob.status = OnboardingStatus.IN_PROGRESS
    ob.started_at = datetime.utcnow()
    db.commit()
    db.refresh(ob)
    return ob


def create_and_start_onboarding(db: Session, employee_id: int) -> Onboarding:
    """Create onboarding + start it in one step. Simple."""
    ob = create_onboarding(db, employee_id)
    if ob.status == OnboardingStatus.NOT_STARTED:
        ob = start_onboarding(db, ob.id)
    return ob


def complete_task(
    db: Session, task_id: int, result: dict | None = None, error: str | None = None
) -> OnboardingTask:
    task = db.query(OnboardingTask).filter(OnboardingTask.id == task_id).first()
    if error:
        task.status = TaskStatus.FAILED
        task.error_message = error
    else:
        task.status = TaskStatus.COMPLETED
        task.result = result or {}
    task.completed_at = datetime.utcnow()
    db.commit()
    db.refresh(task)

    _check_onboarding_completion(db, task.onboarding_id)
    return task


def mark_task_in_progress(db: Session, task_id: int) -> OnboardingTask:
    task = db.query(OnboardingTask).filter(OnboardingTask.id == task_id).first()
    task.status = TaskStatus.IN_PROGRESS
    task.started_at = datetime.utcnow()
    db.commit()
    db.refresh(task)
    return task


def get_next_pending_task(db: Session, onboarding_id: int) -> OnboardingTask | None:
    return (
        db.query(OnboardingTask)
        .filter(
            OnboardingTask.onboarding_id == onboarding_id,
            OnboardingTask.status == TaskStatus.PENDING,
        )
        .order_by(OnboardingTask.order)
        .first()
    )


def _check_onboarding_completion(db: Session, onboarding_id: int) -> None:
    ob = get_onboarding_by_id(db, onboarding_id)
    all_done = all(
        t.status in (TaskStatus.COMPLETED, TaskStatus.SKIPPED) for t in ob.tasks
    )
    if all_done:
        ob.status = OnboardingStatus.COMPLETED
        ob.completed_at = datetime.utcnow()
        emp = db.query(Employee).filter(Employee.id == ob.employee_id).first()
        emp.status = EmploymentStatus.ACTIVE
        db.commit()
