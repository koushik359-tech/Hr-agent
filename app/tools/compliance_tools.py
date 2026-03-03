"""Compliance and policy verification tools."""

import logging
from langchain_core.tools import tool

logger = logging.getLogger(__name__)


@tool
def verify_employee_data(
    employee_name: str,
    email: str,
    department: str,
    job_title: str,
    start_date: str,
    hire_date: str,
) -> dict:
    """Verify that all mandatory employee data fields are complete and valid.
    Returns validation results with any issues found."""
    issues = []

    if not employee_name or len(employee_name.strip()) < 2:
        issues.append("Employee name is missing or too short")
    if not email or "@" not in email:
        issues.append("Invalid email address")
    if not department:
        issues.append("Department is required")
    if not job_title:
        issues.append("Job title is required")
    if not start_date:
        issues.append("Start date is required")
    if not hire_date:
        issues.append("Hire date is required")

    passed = len(issues) == 0
    logger.info(f"[COMPLIANCE] Data verification for {employee_name}: {'PASS' if passed else 'FAIL'}")
    return {
        "employee_name": employee_name,
        "verification_passed": passed,
        "issues": issues,
        "status": "verified" if passed else "needs_attention",
    }


@tool
def run_background_check(employee_name: str, employee_email: str) -> dict:
    """Initiate a background check for the new hire.
    In production, integrates with a provider like Checkr or Sterling."""
    logger.info(f"[COMPLIANCE] Background check initiated for {employee_name}")
    # TODO: integrate with background check provider API
    return {
        "employee_name": employee_name,
        "check_id": f"BGC-{hash(employee_email) % 100000:05d}",
        "status": "initiated",
        "provider": "checkr",
        "estimated_completion_days": 3,
    }
