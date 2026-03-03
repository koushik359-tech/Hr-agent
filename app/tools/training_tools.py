"""Training enrollment and orientation scheduling tools."""

import logging
from langchain_core.tools import tool

logger = logging.getLogger(__name__)


MANDATORY_COURSES = [
    {"course_id": "SEC-101", "name": "Security Awareness Training", "duration_hours": 1},
    {"course_id": "HAR-101", "name": "Harassment Prevention Training", "duration_hours": 1.5},
    {"course_id": "DIV-101", "name": "Diversity & Inclusion Fundamentals", "duration_hours": 1},
    {"course_id": "SAF-101", "name": "Workplace Safety", "duration_hours": 0.5},
    {"course_id": "CUL-101", "name": "Company Culture & Values", "duration_hours": 1},
]


@tool
def enroll_mandatory_training(employee_name: str, employee_email: str) -> dict:
    """Enroll the new hire in all mandatory training courses.
    Returns the list of courses and deadlines."""
    enrolled = []
    for course in MANDATORY_COURSES:
        enrolled.append({
            **course,
            "status": "enrolled",
            "deadline_days": 30,
        })

    logger.info(f"[TRAINING] Enrolled {employee_name} in {len(enrolled)} courses")
    return {
        "employee_name": employee_name,
        "courses_enrolled": enrolled,
        "total_hours": sum(c["duration_hours"] for c in enrolled),
        "lms_platform": "internal_lms",
        "status": "enrolled",
    }


@tool
def schedule_orientation(
    employee_name: str, start_date: str, department: str, is_remote: bool
) -> dict:
    """Schedule a first-day orientation session for the new hire.
    Includes company overview, team introductions, and logistics."""
    agenda = [
        {"time": "09:00", "item": "Welcome & badge/laptop pickup"},
        {"time": "09:30", "item": "Company overview presentation"},
        {"time": "10:30", "item": "HR policies & benefits walkthrough"},
        {"time": "11:30", "item": "IT setup & tool orientation"},
        {"time": "12:00", "item": "Team lunch"},
        {"time": "13:00", "item": f"{department} team introduction"},
        {"time": "14:00", "item": "Meet your buddy/mentor"},
        {"time": "15:00", "item": "Manager 1:1 — 30/60/90 day expectations"},
        {"time": "16:00", "item": "Free time to explore & settle in"},
    ]

    location = "Virtual (Zoom link to be sent)" if is_remote else "HQ — Conference Room A"
    logger.info(f"[TRAINING] Orientation scheduled for {employee_name} on {start_date}")
    return {
        "employee_name": employee_name,
        "date": start_date,
        "location": location,
        "agenda": agenda,
        "status": "scheduled",
    }


@tool
def assign_buddy(employee_name: str, department: str) -> dict:
    """Assign a buddy/mentor from the same department for the new hire's first 90 days.
    In production, queries the employee DB for eligible mentors."""
    logger.info(f"[TRAINING] Buddy assignment initiated for {employee_name} in {department}")
    # TODO: query DB for available mentors in the same department
    return {
        "employee_name": employee_name,
        "buddy_assigned": True,
        "department": department,
        "buddy_program_duration_days": 90,
        "status": "pending_mentor_selection",
        "note": "HR will finalize mentor assignment based on availability.",
    }
