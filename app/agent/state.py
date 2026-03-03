"""LangGraph state definition for the HR onboarding agent."""

from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages


class OnboardingState(TypedDict):
    messages: Annotated[list, add_messages]
    employee_id: int | None
    onboarding_id: int | None
    current_task_id: int | None
    actions_taken: list[str]
    is_complete: bool
