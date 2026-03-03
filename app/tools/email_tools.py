"""Email notification tools for onboarding communications."""

import logging
from langchain_core.tools import tool

from app.config import get_settings

logger = logging.getLogger(__name__)


def _send_email(to: str, subject: str, body: str) -> dict:
    """
    Actual email sending logic. In production, wire up smtplib or
    an email service (SendGrid, SES). For now, logs and returns success.
    """
    settings = get_settings()
    logger.info(f"[EMAIL] To: {to} | Subject: {subject}")
    logger.info(f"[EMAIL] From: {settings.smtp_from}")
    logger.debug(f"[EMAIL] Body: {body[:200]}...")
    # TODO: integrate real SMTP / SendGrid
    return {"sent": True, "to": to, "subject": subject}


@tool
def send_welcome_email(employee_name: str, employee_email: str, start_date: str, department: str) -> dict:
    """Send a personalised welcome email to the new hire with first-day instructions."""
    settings = get_settings()
    subject = f"Welcome to {settings.company_name}, {employee_name}!"
    body = (
        f"Hi {employee_name},\n\n"
        f"We're thrilled to have you join the {department} team at {settings.company_name}!\n\n"
        f"Your first day is {start_date}. Here's what to expect:\n"
        f"  - Orientation at 9:00 AM\n"
        f"  - Laptop & badge pickup at IT desk\n"
        f"  - Lunch with your team at 12:00 PM\n\n"
        f"If you have questions before then, reply to this email.\n\n"
        f"Best,\nHR Team"
    )
    return _send_email(employee_email, subject, body)


@tool
def send_manager_notification(
    manager_email: str, manager_name: str, employee_name: str, start_date: str, department: str
) -> dict:
    """Notify the hiring manager that a new team member is joining and onboarding has started."""
    subject = f"New team member joining: {employee_name}"
    body = (
        f"Hi {manager_name},\n\n"
        f"{employee_name} is joining {department} on {start_date}.\n"
        f"Onboarding is in progress. Please prepare:\n"
        f"  - A 30-60-90 day plan\n"
        f"  - First-week meeting schedule\n"
        f"  - Buddy/mentor assignment\n\n"
        f"Thanks,\nHR Automation"
    )
    return _send_email(manager_email, subject, body)


@tool
def send_team_announcement(
    team_emails: list[str], employee_name: str, job_title: str, start_date: str, fun_fact: str = ""
) -> dict:
    """Send a team-wide announcement introducing the new hire."""
    settings = get_settings()
    subject = f"Please welcome {employee_name} to the team!"
    body = (
        f"Hi team,\n\n"
        f"We're excited to announce that {employee_name} will be joining us as {job_title} "
        f"starting {start_date}.\n"
    )
    if fun_fact:
        body += f"\nFun fact: {fun_fact}\n"
    body += f"\nPlease give them a warm welcome!\n\nBest,\n{settings.company_name} HR"

    results = []
    for email in team_emails:
        results.append(_send_email(email, subject, body))
    return {"sent_count": len(results), "results": results}
