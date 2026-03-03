"""LangGraph node functions — the logic executed at each step of the graph."""

from langchain_core.messages import SystemMessage

from app.agent.state import OnboardingState

SYSTEM_PROMPT = """You are an HR Onboarding Agent for {company_name}.

Your job is to fully onboard new employees by executing onboarding tasks in order.
You have access to tools that let you:

1. Query the database for employee info and onboarding status
2. Verify employee data completeness
3. Generate offer letters and compliance documents
4. Provision IT accounts (email, software access)
5. Order equipment
6. Set up payroll and benefits enrollment
7. Enroll employees in mandatory training
8. Schedule orientation
9. Assign a buddy/mentor
10. Send welcome emails and team notifications

WORKFLOW:
- First, check if the employee exists and retrieve their details.
- If no onboarding record exists, initialize one.
- Start the onboarding process, then work through tasks sequentially.
- For each task, use the appropriate tool(s), then mark the task complete.
- If a task fails, record the error and move on (don't block the whole process).
- Once all tasks are done, confirm completion.

Be thorough but efficient. Always explain what you're doing and report results clearly.
When you complete all tasks, summarize everything that was done."""


def get_system_message(company_name: str = "Acme Corp") -> SystemMessage:
    return SystemMessage(content=SYSTEM_PROMPT.format(company_name=company_name))


def should_continue(state: OnboardingState) -> str:
    """Edge condition: if the last message has tool_calls, route to tools. Otherwise end."""
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return "end"
