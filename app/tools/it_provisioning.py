"""IT provisioning tools — account creation, software access, equipment ordering."""

import logging
from langchain_core.tools import tool

logger = logging.getLogger(__name__)


@tool
def create_corporate_email(first_name: str, last_name: str, department: str) -> dict:
    """Provision a corporate email account for the new employee.
    Returns the generated email address and temporary password."""
    email = f"{first_name.lower()}.{last_name.lower()}@company.com"
    temp_password = "ChangeMeOnFirstLogin!2026"
    logger.info(f"[IT] Created corporate email: {email}")
    # TODO: integrate with Google Workspace / Microsoft 365 API
    return {
        "email": email,
        "temporary_password": temp_password,
        "status": "created",
        "provider": "google_workspace",
    }


@tool
def provision_software_access(
    employee_email: str, department: str, tools_list: list[str] | None = None
) -> dict:
    """Grant access to standard and department-specific software tools.
    Default tools: Slack, Jira, Confluence, GitHub. Extra tools based on department."""
    base_tools = ["Slack", "Jira", "Confluence", "Google Drive"]
    dept_tools = {
        "engineering": ["GitHub", "AWS Console", "Datadog", "VS Code License"],
        "product": ["Figma (view)", "Amplitude", "Productboard"],
        "design": ["Figma", "Adobe Creative Cloud", "Miro"],
        "marketing": ["HubSpot", "Google Analytics", "Canva"],
        "sales": ["Salesforce", "Gong", "LinkedIn Sales Navigator"],
        "hr": ["BambooHR", "Greenhouse", "Culture Amp"],
        "finance": ["NetSuite", "Expensify", "Stripe Dashboard"],
        "support": ["Zendesk", "Intercom"],
    }
    granted = base_tools + dept_tools.get(department.lower(), [])
    if tools_list:
        granted = list(set(granted + tools_list))

    logger.info(f"[IT] Provisioned {len(granted)} tools for {employee_email}")
    return {
        "employee_email": employee_email,
        "tools_granted": granted,
        "status": "provisioned",
    }


@tool
def order_equipment(
    employee_name: str, is_remote: bool, department: str, location: str | None = None
) -> dict:
    """Order standard equipment for the new hire (laptop, monitor, peripherals).
    Remote employees get a home-office kit shipped."""
    standard_kit = ["MacBook Pro 14-inch", "Magic Keyboard", "Magic Mouse", "USB-C Hub"]
    if department.lower() == "engineering":
        standard_kit.append("27-inch External Monitor")
        standard_kit.append("Noise-cancelling Headphones")
    if department.lower() == "design":
        standard_kit.append("32-inch 4K Display")
        standard_kit.append("Wacom Tablet")

    delivery = "shipped to home address" if is_remote else f"ready at {location or 'HQ'} IT desk"
    logger.info(f"[IT] Equipment ordered for {employee_name}: {delivery}")
    return {
        "employee_name": employee_name,
        "items": standard_kit,
        "delivery_method": delivery,
        "estimated_days": 3 if is_remote else 0,
        "status": "ordered",
    }
