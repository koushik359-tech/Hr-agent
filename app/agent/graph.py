"""LangGraph graph construction — wires up the onboarding agent."""

from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from app.config import get_settings
from app.agent.state import OnboardingState
from app.agent.nodes import get_system_message, should_continue

from app.tools.db_tools import (
    fetch_employee_by_id,
    list_all_employees,
    fetch_onboarding_status,
    initialize_and_start_onboarding,
    get_next_task,
    complete_onboarding_task,
)
from app.tools.email_tools import (
    send_welcome_email,
    send_manager_notification,
    send_team_announcement,
)
from app.tools.it_provisioning import (
    create_corporate_email,
    provision_software_access,
    order_equipment,
)
from app.tools.document_tools import (
    generate_offer_letter,
    generate_compliance_documents,
)
from app.tools.compliance_tools import (
    verify_employee_data,
    run_background_check,
)
from app.tools.training_tools import (
    enroll_mandatory_training,
    schedule_orientation,
    assign_buddy,
)
from app.tools.payroll_tools import (
    setup_payroll,
    enroll_benefits,
)

ALL_TOOLS = [
    fetch_employee_by_id,
    list_all_employees,
    fetch_onboarding_status,
    initialize_and_start_onboarding,
    get_next_task,
    complete_onboarding_task,
    send_welcome_email,
    send_manager_notification,
    send_team_announcement,
    create_corporate_email,
    provision_software_access,
    order_equipment,
    generate_offer_letter,
    generate_compliance_documents,
    verify_employee_data,
    run_background_check,
    enroll_mandatory_training,
    schedule_orientation,
    assign_buddy,
    setup_payroll,
    enroll_benefits,
]


def _build_model():
    settings = get_settings()
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        api_key=settings.openai_api_key,
    ).bind_tools(ALL_TOOLS)


def agent_node(state: OnboardingState) -> dict:
    settings = get_settings()
    system_msg = get_system_message(settings.company_name)
    model = _build_model()
    response = model.invoke([system_msg] + state["messages"])
    return {"messages": [response]}


def build_onboarding_graph() -> StateGraph:
    tool_node = ToolNode(ALL_TOOLS)

    graph = StateGraph(OnboardingState)
    graph.add_node("agent", agent_node)
    graph.add_node("tools", tool_node)

    graph.set_entry_point("agent")
    graph.add_conditional_edges("agent", should_continue, {"tools": "tools", "end": END})
    graph.add_edge("tools", "agent")

    return graph.compile()


onboarding_agent = build_onboarding_graph()
