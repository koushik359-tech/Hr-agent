"""Payroll setup tools."""

import logging
from langchain_core.tools import tool

logger = logging.getLogger(__name__)


@tool
def setup_payroll(
    employee_name: str, employee_email: str, salary: str | None = None, start_date: str = ""
) -> dict:
    """Add the new hire to the payroll system.
    In production, integrates with ADP, Gusto, or Rippling."""
    logger.info(f"[PAYROLL] Setting up payroll for {employee_name}")
    return {
        "employee_name": employee_name,
        "payroll_provider": "gusto",
        "status": "pending_bank_details",
        "salary_on_file": salary or "to_be_confirmed",
        "pay_schedule": "bi-weekly",
        "first_pay_date": "calculated_from_start_date",
        "action_needed": "Employee must submit bank account details via payroll portal.",
    }


@tool
def enroll_benefits(employee_name: str, employee_email: str, start_date: str) -> dict:
    """Initiate benefits enrollment for health, dental, vision, and retirement plans."""
    benefits = [
        {"plan": "Health Insurance (PPO)", "status": "enrollment_open", "deadline_days": 30},
        {"plan": "Dental Insurance", "status": "enrollment_open", "deadline_days": 30},
        {"plan": "Vision Insurance", "status": "enrollment_open", "deadline_days": 30},
        {"plan": "401(k) Retirement Plan", "status": "enrollment_open", "deadline_days": 60},
        {"plan": "Life Insurance (1x salary)", "status": "auto_enrolled"},
        {"plan": "Employee Assistance Program", "status": "auto_enrolled"},
    ]
    logger.info(f"[PAYROLL] Benefits enrollment initiated for {employee_name}")
    return {
        "employee_name": employee_name,
        "benefits": benefits,
        "enrollment_portal": "https://benefits.company.com",
        "status": "enrollment_initiated",
    }
