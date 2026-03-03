"""Document generation tools — offer letters, compliance forms, checklists."""

import logging
from datetime import date
from langchain_core.tools import tool

from app.config import get_settings

logger = logging.getLogger(__name__)


@tool
def generate_offer_letter(
    employee_name: str,
    job_title: str,
    department: str,
    start_date: str,
    salary: str | None = None,
) -> dict:
    """Generate a formal offer letter for the new hire. Returns the letter content."""
    settings = get_settings()
    letter = (
        f"{settings.company_name}\n"
        f"{'=' * 40}\n\n"
        f"Date: {date.today().isoformat()}\n\n"
        f"Dear {employee_name},\n\n"
        f"We are pleased to offer you the position of {job_title} in our "
        f"{department} department at {settings.company_name}.\n\n"
        f"Start Date: {start_date}\n"
    )
    if salary:
        letter += f"Annual Compensation: {salary}\n"
    letter += (
        f"\nThis offer is contingent upon successful completion of a background check "
        f"and verification of your eligibility to work.\n\n"
        f"Please sign and return this letter by your start date.\n\n"
        f"We look forward to having you on the team!\n\n"
        f"Sincerely,\nHuman Resources\n{settings.company_name}"
    )
    logger.info(f"[DOC] Generated offer letter for {employee_name}")
    return {"document_type": "offer_letter", "content": letter, "status": "generated"}


@tool
def generate_compliance_documents(employee_name: str, employee_email: str) -> dict:
    """Prepare standard compliance documents: NDA, I-9, W-4, policy acknowledgement.
    In production these would be actual PDF forms. Returns a list of documents queued."""
    docs = [
        {"name": "Non-Disclosure Agreement (NDA)", "status": "pending_signature"},
        {"name": "Form I-9 (Employment Eligibility)", "status": "pending_completion"},
        {"name": "Form W-4 (Tax Withholding)", "status": "pending_completion"},
        {"name": "Employee Handbook Acknowledgement", "status": "pending_signature"},
        {"name": "Acceptable Use Policy", "status": "pending_signature"},
        {"name": "Code of Conduct Agreement", "status": "pending_signature"},
    ]
    logger.info(f"[DOC] Prepared {len(docs)} compliance docs for {employee_name}")
    return {
        "employee_name": employee_name,
        "employee_email": employee_email,
        "documents": docs,
        "delivery_method": "email_with_e-sign_link",
        "status": "sent_for_signature",
    }
